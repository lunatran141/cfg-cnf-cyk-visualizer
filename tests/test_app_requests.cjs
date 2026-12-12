"use strict";
// Chạy app.js thật trong VM; thay DOM và HTTP để kiểm tra lỗi/race mà không chờ 30s.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");

function harness(fetch) {
    const nodes = new Map(), timers = new Map(), events = [];
    let timerID = 0;
    const element = () => ({ value: "S -> a", hidden: true, scrollTop: 0, children: [],
        set innerHTML(value) { this.children = []; },
        classList: { add() {}, remove() {} }, appendChild(child) { this.children.push(child); }, replaceChildren() { this.children = []; },
        setAttribute() {}, addEventListener() {}, focus() {}, setSelectionRange() {} });
    const document = {
        querySelector(selector) {
            if (!nodes.has(selector)) nodes.set(selector, element());
            return nodes.get(selector);
        },
        querySelectorAll() { return []; }, createElement: element,
        createDocumentFragment: element,
    };
    const window = {
        setTimeout(fn, ms) { const id = ++timerID; timers.set(id, { fn, ms }); return id; },
        clearTimeout(id) { timers.delete(id); },
        CYKTableView: { reset() { events.push("table-reset"); } },
        ParseTreeView: { reset() { events.push("tree-reset"); } },
    };
    const context = vm.createContext({ document, window, fetch, AbortController, console });
    vm.runInContext(fs.readFileSync(path.join(__dirname, "../app/static/js/app.js"), "utf8"), context);
    // Giữ nguyên orchestration của submitAction; quan sát riêng đầu ra và busy state.
    context.record = (kind, value) => events.push({ kind, value });
    vm.runInContext(`
        const realShowErrors = showErrors;
        validateClientInputs = () => true;
        showErrors = (errors, title) => { window.CYKTableView.reset(); window.ParseTreeView.reset(); record("error", errors); record("title", title); };
        showSuccessResult = data => record("success", data);
    `, context);
    events.length = 0;
    return { events, timers, context, nodes,
        run: () => vm.runInContext('submitAction("cyk")', context),
        busy: () => vm.runInContext("isBusy", context),
        changeInput: () => vm.runInContext("invalidatePendingRequest()", context),
        expire() { const timer = [...timers.values()].find(x => x.ms === 30000); assert.ok(timer); timer.fn(); },
    };
}
function deferred() {
    let resolve, reject;
    const promise = new Promise((a, b) => { resolve = a; reject = b; });
    return { promise, resolve, reject };
}
const ok = () => ({ ok: true, json: async () => ({ success: true }) });
const errors = h => h.events.filter(e => e.kind === "error");

test("Mất kết nối mở lại nút, dọn kết quả và lần gửi sau thành công", async () => {
    let fail = true;
    const h = harness(async () => { if (fail) throw new Error("offline"); return ok(); });
    await h.run();
    assert.equal(errors(h)[0].value[0].code, "NETWORK_ERROR");
    assert.equal(h.busy(), false); assert.equal(h.timers.size, 0);
    assert.ok(h.events.filter(x => x === "table-reset").length >= 2);
    fail = false; await h.run();
    assert.equal(h.events.filter(e => e.kind === "success").length, 1);
});

test("Phản hồi không phải JSON không làm treo busy", async () => {
    const h = harness(async () => ({ ok: false, json: async () => { throw new SyntaxError("html"); } }));
    await h.run();
    assert.equal(errors(h)[0].value[0].code, "SERVER_ERROR");
    assert.equal(h.busy(), false); assert.equal(h.timers.size, 0);
});

test("Timeout lúc fetch báo đúng lỗi và cho gửi lại", async () => {
    const h = harness((_, options) => new Promise((resolve, reject) => {
        options.signal.addEventListener("abort", () => reject(Object.assign(new Error(), { name: "AbortError" })));
    }));
    const pending = h.run(); assert.equal(h.busy(), true);
    h.expire(); await pending;
    assert.equal(errors(h)[0].value[0].code, "REQUEST_TIMEOUT");
    assert.equal(h.busy(), false); assert.equal(h.timers.size, 0);
});

test("Timeout bao phủ cả thời gian đọc response.json", async () => {
    const body = deferred();
    const h = harness(async (_, options) => {
        options.signal.addEventListener("abort", () => body.reject(Object.assign(new Error(), { name: "AbortError" })));
        return { ok: true, json: () => body.promise };
    });
    const pending = h.run(); await Promise.resolve();
    h.expire(); await pending;
    assert.equal(errors(h)[0].value[0].code, "REQUEST_TIMEOUT");
    assert.equal(h.busy(), false);
});

test("Hủy do sửa input không bị báo nhầm timeout", async () => {
    const h = harness((_, options) => new Promise((resolve, reject) => {
        options.signal.addEventListener("abort", () => reject(Object.assign(new Error(), { name: "AbortError" })));
    }));
    const pending = h.run(); h.changeInput(); await pending;
    assert.equal(errors(h).length, 0); assert.equal(h.busy(), false);
    assert.equal(h.timers.size, 0);
});

test("Phản hồi cũ đến muộn không render và không mở khóa request mới", async () => {
    const a = deferred(), b = deferred(); let calls = 0;
    const h = harness(() => (++calls === 1 ? a.promise : b.promise));
    const first = h.run(); h.changeInput(); const second = h.run();
    a.resolve(ok()); await first;
    assert.equal(h.events.filter(e => e.kind === "success").length, 0);
    assert.equal(h.busy(), true); assert.equal(h.timers.size, 1);
    b.resolve(ok()); await second;
    assert.equal(h.events.filter(e => e.kind === "success").length, 1);
    assert.equal(h.busy(), false); assert.equal(h.timers.size, 0);
});

test("JSON sai envelope hoặc renderer lỗi đều dọn bảng và phục hồi", async () => {
    const h = harness(async () => ({ ok: true, json: async () => [] }));
    await h.run(); assert.equal(errors(h)[0].value[0].code, "SERVER_ERROR");
    h.context.fetch = async () => ok();
    vm.runInContext('showSuccessResult = () => { throw new TypeError("missing grammar"); }', h.context);
    await h.run();
    assert.equal(errors(h).length, 2); assert.equal(h.busy(), false);
});

test("HTTP lỗi có thông báo dự phòng và hiển thị các mã lỗi bằng tiếng Việt", async () => {
    const h = harness(async () => ({ ok: false, status: 500, json: async () => ({ success: false, errors: [] }) }));
    await h.run();
    assert.equal(errors(h)[0].value.length, 1);
    assert.equal(errors(h)[0].value[0].code, "REQUEST_ERROR");
    assert.equal(h.events.find(e => e.kind === "title").value, "Lỗi máy chủ");
    assert.equal(h.busy(), false);

    // Đi qua submitAction và showErrors thật, kiểm tra nhãn đã gắn vào DOM.
    vm.runInContext("showErrors = realShowErrors", h.context);
    const cases = [
        [400, "INVALID_JSON", "Yêu cầu không hợp lệ"],
        [400, "INVALID_INPUT_TYPE", "Sai kiểu dữ liệu"],
        [400, "MISSING_ARROW", "Thiếu mũi tên"],
        [400, "EMPTY_WORD", "Thiếu chuỗi kiểm tra"],
        [413, "PAYLOAD_TOO_LARGE", "Dữ liệu quá lớn"],
        [413, "PROCESSING_LIMIT_EXCEEDED", "Dữ liệu vượt giới hạn trình diễn"],
        [500, "CNF_VALIDATION_FAILED", "Chuyển đổi CNF chưa thành công"],
        [500, "INTERNAL_ERROR", "Lỗi máy chủ"],
        [400, "UNRECOGNIZED_ERROR", "Lỗi chưa xác định"],
    ];
    for (const [status, code, label] of cases) {
        h.context.fetch = async () => ({ ok: false, status,
            json: async () => ({ success: false, errors: [{ code,
                message: "Không thể xử lý dữ liệu đã nhập.", suggestion: "Vui lòng kiểm tra và thử lại." }] }) });
        await h.run();
        const items = h.nodes.get("#error-list").children;
        assert.equal(items.length, 1);
        const item = items[0];
        const badge = item.children[0].children[1];
        assert.equal(badge.textContent, label, code);
        assert.equal(badge.title, code); // Mã gốc chỉ dùng để tra cứu kỹ thuật.
        assert.equal(item.children[1].textContent, "Không thể xử lý dữ liệu đã nhập.");
        assert.equal(item.children[2].textContent, "Gợi ý: Vui lòng kiểm tra và thử lại.");
        assert.equal(h.nodes.get("#error-panel").hidden, false);
        assert.equal(h.nodes.get("#error-summary-title").textContent,
            status >= 500 ? "Lỗi máy chủ" : status === 413 ? "Dữ liệu vượt giới hạn trình diễn" : "Dữ liệu chưa hợp lệ");
        assert.equal(h.busy(), false);
    }
});
