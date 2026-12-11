"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const { createModel, stepAt, nextStep, previousStep, resetModel, finishModel,
    cellView, cellPlacement } = require("../app/static/js/cyk-table.js");

function small() {
    return { table: { size: 2, tokens: ["a", "b"], rows: [[["A"], ["B"]], [["S"]]] },
        trace: [
            { start: 0, length: 1, variable: "A", entries: [{ start: 0, length: 1,
                variable: "A", source: "terminal", token: "a", split: null, rule_rhs: ["a"] }] },
            { start: 0, length: 2, variable: "S", entries: [{ start: 0, length: 2,
                variable: "S", source: "binary", split: 1, rule_rhs: ["A", "B"],
                left_variable: "A", right_variable: "B" }] },
            { start: 1, length: 1, variable: "B", entries: [{ start: 1, length: 1,
                variable: "B", source: "terminal", token: "b", split: null, rule_rhs: ["b"] }] },
        ] };
}

// Fixture S -> SS | a: mỗi ô có S và mọi điểm chia là backpointer hợp lệ.
function ambiguous(n = 4) {
    const rows = [];
    const trace = [];
    for (let length = 1; length <= n; length++) {
        const row = [];
        for (let start = 0; start <= n - length; start++) {
            row.push(["S"]);
            const entries = length === 1 ? [{ start, length, variable: "S", source: "terminal",
                token: "a", split: null, rule_rhs: ["a"] }] :
                Array.from({ length: length - 1 }, (_, i) => ({ start, length, variable: "S",
                    source: "binary", split: i + 1, rule_rhs: ["S", "S"],
                    left_variable: "S", right_variable: "S" }));
            trace.push({ start, length, variable: "S", entries });
        }
        rows.push(row);
    }
    return { table: { size: n, tokens: Array(n).fill("a"), rows }, trace };
}

function visibleRows(model) {
    return Array.from({ length: model.n }, (_, i) =>
        Array.from({ length: model.n - i }, (_, start) => cellView(model, start, i + 1).variables));
}

test("Dữ liệu API không bị sửa hoặc dùng chung mảng mutable", () => {
    const input = small();
    const before = JSON.stringify(input);
    const model = createModel(input);
    nextStep(model);
    model.tokens[0] = "changed";
    model.cells[0].entries[0].rule_rhs[0] = "changed";
    assert.equal(JSON.stringify(input), before);
});

test("Bảng ab có ba bước và tiến/lùi đúng kết quả từng ô", () => {
    const model = createModel(small());
    assert.equal(model.total, 3);
    assert.equal(cellView(model, 0, 1).status, "pending");
    assert.deepEqual(cellView(model, 0, 2).entries, []);
    nextStep(model);
    assert.deepEqual(cellView(model, 0, 1).variables, ["A"]);
    nextStep(model);
    const step = nextStep(model);
    assert.deepEqual(step.left, { start: 0, length: 1 });
    assert.deepEqual(step.right, { start: 1, length: 1 });
    assert.deepEqual(cellView(model, 0, 2).variables, ["S"]);
    previousStep(model);
    assert.deepEqual(cellView(model, 0, 2).variables, []);
    assert.equal(cellView(model, 0, 2).status, "pending");
    assert.deepEqual(cellView(model, 1, 1).variables, ["B"]);
});

test("Chưa xét khác ô rỗng đã xét; không để lộ trace tương lai", () => {
    const data = small();
    data.table.tokens[1] = "x";
    data.table.rows = [[["A"], []], [[]]];
    data.trace = [data.trace[0]];
    const model = createModel(data);
    assert.equal(cellView(model, 1, 1).status, "pending");
    nextStep(model); nextStep(model);
    assert.equal(cellView(model, 1, 1).status, "complete");
    assert.deepEqual(cellView(model, 1, 1).variables, []);
    assert.equal(stepAt(model, 3).entries.length, 0);
    nextStep(model);
    assert.equal(cellView(model, 0, 2).status, "complete");
});

test("Thứ tự length/start/split có đầy đủ các điểm chia, kể cả không thêm biến", () => {
    const model = createModel(ambiguous(4));
    assert.equal(model.total, 14);
    const steps = Array.from({ length: model.total }, (_, i) => stepAt(model, i + 1));
    assert.deepEqual(steps.slice(0, 4).map(x => [x.start, x.length, x.split]),
        [[0, 1, null], [1, 1, null], [2, 1, null], [3, 1, null]]);
    assert.deepEqual(steps.slice(-3).map(x => [x.start, x.length, x.split]),
        [[0, 4, 1], [0, 4, 2], [0, 4, 3]]);
    for (const step of steps.filter(x => x.split !== null)) {
        assert.ok(model.byKey.get(`${step.left.start}:${step.left.length}`).lastStep < step.number);
        assert.ok(model.byKey.get(`${step.right.start}:${step.right.length}`).lastStep < step.number);
    }
});

test("Previous không xóa S còn được split trước đóng góp; chỉ hiện trace đã đi qua", () => {
    const model = createModel(ambiguous());
    finishModel(model);
    assert.equal(cellView(model, 0, 4).entries.length, 3);
    previousStep(model);
    assert.deepEqual(cellView(model, 0, 4).variables, ["S"]);
    assert.equal(cellView(model, 0, 4).entries.length, 2);
    previousStep(model);
    assert.deepEqual(cellView(model, 0, 4).variables, ["S"]);
    assert.equal(cellView(model, 0, 4).entries.length, 1);
    previousStep(model);
    assert.deepEqual(cellView(model, 0, 4).variables, []);
    assert.equal(cellView(model, 0, 4).status, "pending");
});

test("Đảo trace và entry trùng không thay đổi danh sách bước hoặc kết quả", () => {
    const a = ambiguous();
    const b = JSON.parse(JSON.stringify(a));
    b.trace.reverse();
    b.trace.forEach(group => { group.entries.reverse(); group.entries.push(group.entries[0]); });
    const modelA = createModel(a);
    const modelB = createModel(b);
    for (let i = 1; i <= modelA.total; i++) assert.deepEqual(stepAt(modelA, i), stepAt(modelB, i));
    finishModel(modelA); finishModel(modelB);
    assert.deepEqual(visibleRows(modelA), visibleRows(modelB));
});

test("Next/Previous ở biên và Reset lặp lại an toàn", () => {
    const model = createModel(small());
    assert.equal(previousStep(model), null);
    for (let repeat = 0; repeat < 5; repeat++) {
        finishModel(model);
        assert.equal(nextStep(model), null);
        while (previousStep(model)) { /* lùi hết */ }
        assert.equal(model.cursor, 0);
        assert.ok(model.cells.every(cell => cell.counts.size === 0));
        nextStep(model);
        resetModel(model); resetModel(model);
        assert.equal(model.cursor, 0);
    }
});

test("Xem toàn bộ rồi Previous giống tiến từng bước rồi Previous", () => {
    const fast = createModel(ambiguous());
    const slow = createModel(ambiguous());
    finishModel(fast);
    while (nextStep(slow)) { /* đi hết */ }
    while (fast.cursor) {
        assert.deepEqual(visibleRows(fast), visibleRows(slow));
        previousStep(fast); previousStep(slow);
    }
});

test("Epsilon có 0 ô, 0 bước; bảng một token có đúng một bước", () => {
    const empty = createModel({ table: { size: 0, tokens: [], rows: [] }, trace: [] });
    assert.equal(empty.total, 0);
    assert.equal(empty.cells.length, 0);
    assert.equal(nextStep(empty), null);
    assert.equal(previousStep(empty), null);
    finishModel(empty); resetModel(empty);
    const one = createModel({ table: { size: 1, tokens: ["id"], rows: [[["E"]]] },
        trace: [{ start: 0, length: 1, variable: "E", entries: [{ start: 0, length: 1,
            variable: "E", source: "terminal", token: "id", split: null, rule_rhs: ["id"] }] }] });
    nextStep(one);
    assert.deepEqual(cellView(one, 0, 1).variables, ["E"]);
});

test("Tọa độ hiển thị tạo tam giác, ô cha nằm giữa hai token biên", () => {
    for (let n = 1; n <= 8; n++) {
        const used = new Set();
        for (let length = 1; length <= n; length++) {
            for (let start = 0; start <= n - length; start++) {
                const p = cellPlacement(n, start, length);
                assert.equal(p.row, n - length + 1);
                assert.equal(p.column, ((2 * start + 2) + (2 * (start + length - 1) + 2)) / 2);
                assert.ok(!used.has(`${p.row}:${p.column}`));
                used.add(`${p.row}:${p.column}`);
            }
        }
        assert.equal(used.size, n * (n + 1) / 2);
    }
});

test("Bảng 50 token không lưu snapshot bảng cho từng bước", () => {
    const model = createModel(ambiguous(50));
    assert.equal(model.cells.length, 1275);
    assert.equal(model.total, 20875);
    assert.equal(model.steps, undefined);
    finishModel(model);
    assert.equal(stepAt(model, model.total).split, 49);
    assert.deepEqual(cellView(model, 0, 50).variables, ["S"]);
    previousStep(model);
    assert.deepEqual(cellView(model, 0, 50).variables, ["S"]);
});

test("Từ chối dữ liệu thiếu, bảng sai kích thước và trace không nhất quán", () => {
    assert.throws(() => createModel(null), TypeError);
    for (const mutate of [
        data => { data.table.size = 3; },
        data => { data.table.rows[0].pop(); },
        data => { data.trace = []; },
        data => { data.trace[1].entries[0].split = 0; },
        data => { data.trace[1].entries[0].right_variable = "Z"; },
    ]) {
        const data = small(); mutate(data);
        assert.throws(() => createModel(data), TypeError);
    }
    const model = createModel(small());
    assert.equal(stepAt(model, 0), null);
    assert.equal(stepAt(model, 4), null);
    assert.equal(cellView(model, 10, 1), null);
});

// Pytest cấp phản hồi API thật qua file tạm, không dùng fixture tự tính CYK.
if (process.env.T20_API_FIXTURE_FILE) {
    const cases = JSON.parse(fs.readFileSync(process.env.T20_API_FIXTURE_FILE, "utf8"));
    for (const item of cases) {
        test(`API thật: ${item.name} — bảng cuối/tiến/lùi/reset khớp dữ liệu backend`, () => {
            const before = JSON.stringify(item.cyk);
            const model = createModel(item.cyk);
            while (nextStep(model)) { /* trình diễn tới cuối */ }
            assert.deepEqual(visibleRows(model), item.cyk.table.rows);
            for (let repeat = 0; repeat < 3; repeat++) {
                const amount = Math.min(model.total, 7);
                for (let i = 0; i < amount; i++) previousStep(model);
                for (let i = 0; i < amount; i++) nextStep(model);
                assert.deepEqual(visibleRows(model), item.cyk.table.rows);
            }
            resetModel(model);
            assert.ok(model.cells.every(cell => cellView(model, cell.start, cell.length).status === "pending"));
            finishModel(model);
            assert.deepEqual(visibleRows(model), item.cyk.table.rows);
            assert.equal(JSON.stringify(item.cyk), before);
        });
    }
}
