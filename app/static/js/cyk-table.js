"use strict";

/** T20: trình diễn bảng/backpointer đã có; không chạy lại thuật toán CYK. */
(function (host) {
    const key = (start, length) => `${start}:${length}`;
    const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    const sorted = (values) => [...values].sort();
    const cellText = (cell) => `T[${cell.start}, ${cell.length}]`;
    const ruleText = (entry) => `${entry.variable} → ${entry.rule_rhs.join(" ")}`;

    function createModel(cyk) {
        const table = cyk?.table;
        if (!table || !Array.isArray(table.tokens) || !Array.isArray(table.rows) ||
            !Array.isArray(cyk.trace) || table.size !== table.tokens.length ||
            table.tokens.some(token => typeof token !== "string") ||
            table.rows.length !== table.size) {
            throw new TypeError("Dữ liệu bảng CYK chưa hợp lệ.");
        }
        const n = table.size;
        const cells = [];
        const byKey = new Map();
        let total = 0;
        for (let length = 1; length <= n; length += 1) {
            const row = table.rows[length - 1];
            if (!Array.isArray(row) || row.length !== n - length + 1) {
                throw new TypeError("Kích thước hàng CYK chưa hợp lệ.");
            }
            row.forEach((variables, start) => {
                if (!Array.isArray(variables) || variables.some(v => typeof v !== "string")) {
                    throw new TypeError("Tập biến trong ô CYK chưa hợp lệ.");
                }
                const count = length === 1 ? 1 : length - 1;
                const cell = { start, length, finalVariables: sorted(new Set(variables)),
                    firstStep: total + 1, lastStep: total + count,
                    entries: [], bySplit: new Map(), counts: new Map(), identities: new Set() };
                total += count;
                cells.push(cell);
                byKey.set(key(start, length), cell);
            });
        }
        const tokens = [...table.tokens];
        for (const group of cyk.trace) {
            const cell = byKey.get(key(group.start, group.length));
            if (!cell || !Array.isArray(group.entries)) {
                throw new TypeError("Truy vết không khớp bảng CYK.");
            }
            for (const raw of group.entries) {
                if (raw.start !== cell.start || raw.length !== cell.length ||
                    raw.variable !== group.variable || !Array.isArray(raw.rule_rhs) ||
                    !cell.finalVariables.includes(raw.variable)) {
                    throw new TypeError("Backpointer không khớp ô CYK.");
                }
                const terminal = raw.source === "terminal" && cell.length === 1 &&
                    raw.split == null && raw.token === tokens[cell.start] &&
                    same(raw.rule_rhs, [raw.token]);
                const binary = raw.source === "binary" && cell.length > 1 &&
                    Number.isInteger(raw.split) && raw.split >= 1 && raw.split < cell.length &&
                    same(raw.rule_rhs, [raw.left_variable, raw.right_variable]) &&
                    byKey.get(key(cell.start, raw.split))?.finalVariables.includes(raw.left_variable) &&
                    byKey.get(key(cell.start + raw.split, cell.length - raw.split))?.finalVariables.includes(raw.right_variable);
                if (!terminal && !binary) throw new TypeError("Backpointer chưa hợp lệ.");
                const entry = { variable: raw.variable, rule_rhs: [...raw.rule_rhs],
                    start: raw.start, length: raw.length, source: raw.source,
                    split: binary ? raw.split : null, token: terminal ? raw.token : null,
                    left_variable: binary ? raw.left_variable : null,
                    right_variable: binary ? raw.right_variable : null };
                const identity = JSON.stringify(entry);
                if (cell.identities.has(identity)) continue;
                cell.identities.add(identity);
                entry.stepNumber = cell.firstStep + (binary ? entry.split - 1 : 0);
                cell.entries.push(entry);
            }
        }
        for (const cell of cells) {
            cell.entries.sort((a, b) => a.stepNumber - b.stepNumber ||
                (JSON.stringify(a) < JSON.stringify(b) ? -1 : JSON.stringify(a) > JSON.stringify(b) ? 1 : 0));
            if (!same(sorted(new Set(cell.entries.map(entry => entry.variable))), cell.finalVariables)) {
                throw new TypeError("Bảng và truy vết chưa đủ dữ liệu nhất quán.");
            }
            for (const entry of cell.entries) {
                if (!cell.bySplit.has(entry.split)) cell.bySplit.set(entry.split, []);
                cell.bySplit.get(entry.split).push(entry);
            }
            delete cell.identities;
        }
        return { tokens, n, cells, byKey, total, cursor: 0 };
    }

    // Không tạo O(n³) đối tượng bước. Tìm ô chứa số bước bằng tìm kiếm nhị phân.
    function stepAt(model, number) {
        if (!Number.isInteger(number) || number < 1 || number > model.total) return null;
        let low = 0;
        let high = model.cells.length - 1;
        while (low <= high) {
            const mid = Math.floor((low + high) / 2);
            const cell = model.cells[mid];
            if (number < cell.firstStep) high = mid - 1;
            else if (number > cell.lastStep) low = mid + 1;
            else {
                const split = cell.length === 1 ? null : number - cell.firstStep + 1;
                return { number, start: cell.start, length: cell.length, split,
                    entries: cell.bySplit.get(split) || [],
                    left: split === null ? null : { start: cell.start, length: split },
                    right: split === null ? null : {
                        start: cell.start + split, length: cell.length - split } };
            }
        }
        return null;
    }

    function applyEntries(cell, entries, direction) {
        for (const entry of entries) {
            const count = (cell.counts.get(entry.variable) || 0) + direction;
            if (count > 0) cell.counts.set(entry.variable, count);
            else cell.counts.delete(entry.variable);
        }
    }

    function nextStep(model) {
        const step = stepAt(model, model.cursor + 1);
        if (!step) return null;
        applyEntries(model.byKey.get(key(step.start, step.length)), step.entries, 1);
        model.cursor += 1;
        return step;
    }

    function previousStep(model) {
        const step = stepAt(model, model.cursor);
        if (!step) return null;
        applyEntries(model.byKey.get(key(step.start, step.length)), step.entries, -1);
        model.cursor -= 1;
        return step;
    }

    function resetModel(model) {
        model.cells.forEach(cell => cell.counts.clear());
        model.cursor = 0;
    }

    function finishModel(model) {
        resetModel(model);
        model.cells.forEach(cell => applyEntries(cell, cell.entries, 1));
        model.cursor = model.total;
    }

    function cellView(model, start, length) {
        const cell = model.byKey.get(key(start, length));
        if (!cell) return null;
        return { start, length, variables: sorted(cell.counts.keys()),
            status: model.cursor < cell.firstStep ? "pending" :
                model.cursor < cell.lastStep ? "partial" : "complete",
            entries: cell.entries.filter(entry => entry.stepNumber <= model.cursor),
            splitsSeen: Math.max(0, Math.min(cell.lastStep, model.cursor) - cell.firstStep + 1) };
    }

    function cellPlacement(n, start, length) {
        return { row: n - length + 1, column: 2 * start + length + 1, span: 2 };
    }

    const state = { model: null, selected: null, buttons: new Map(), marked: new Set() };
    const $ = id => document.getElementById(id);
    const el = (tag, text, className) => {
        const item = document.createElement(tag);
        if (text !== undefined) item.textContent = String(text);
        if (className) item.className = className;
        return item;
    };
    const setText = values => values.length ? `{${values.join(", ")}}` : "∅";
    const statusText = status => ({ pending: "Chưa xét", partial: "Đang xét", complete: "Đã xét" })[status];
    function setFormal(element, text) {
        if (host.FormalText?.render) host.FormalText.render(element, text);
        else element.textContent = String(text);
    }
    function fact(list, name, value, formatted = false) {
        const dd = el("dd");
        if (formatted) setFormal(dd, value);
        else dd.textContent = String(value);
        list.append(el("dt", name), dd);
    }

    function renderInspector() {
        const model = state.model;
        const panel = $("cyk-cell-inspector");
        panel.replaceChildren();
        if (!model || !state.selected) return;
        const view = cellView(model, state.selected.start, state.selected.length);
        panel.append(el("h4", `Ô đang chọn: ${cellText(view)}`));
        const facts = el("dl", undefined, "cyk-cell-facts");
        fact(facts, "Trạng thái", statusText(view.status));
        fact(facts, "start (từ 0)", view.start);
        fact(facts, "length (độ dài)", view.length);
        fact(facts, "Đoạn con [i, j] (đánh số từ 1)", `[${view.start + 1}, ${view.start + view.length}]`);
        fact(facts, "Chuỗi con", model.tokens.slice(view.start, view.start + view.length).join(" "));
        fact(facts, "Tập biến hiện tại", view.status === "pending" ? "Chưa xét" : setText(view.variables), view.status !== "pending");
        if (view.length > 1) fact(facts, "Điểm chia đã xét", `${view.splitsSeen}/${view.length - 1}`);
        panel.append(facts);
        if (view.status === "pending") {
            panel.append(el("p", "Ô này chưa được xét. Chọn Tiếp theo để trình diễn các bước.", "cyk-inspector-note"));
            return;
        }
        const current = stepAt(model, model.cursor);
        if (current && current.start === view.start && current.length === view.length && current.split !== null) {
            const active = el("p", `Bước hiện tại: split = ${current.split}; trái ${cellText(current.left)}, phải ${cellText(current.right)}.`, "cyk-active-detail");
            panel.append(active);
        }
        if (!view.entries.length) {
            panel.append(el("p", view.status === "complete" ?
                "Không có phép thêm biến được ghi nhận cho ô này." :
                "Chưa có phép thêm biến được ghi nhận ở các điểm chia đã xét.", "cyk-inspector-note"));
            return;
        }
        panel.append(el("h5", `Luật và lý do thêm biến (${view.entries.length})`));
        const list = el("ul", undefined, "cyk-entry-list");
        for (const entry of view.entries) {
            const item = el("li");
            const ruleEl = el("strong");
            setFormal(ruleEl, ruleText(entry));
            item.append(ruleEl);
            if (entry.source === "terminal") {
                const desc = el("p");
                setFormal(desc, `Token ${entry.start + 1} là “${entry.token}”. Theo luật trên, thêm ${entry.variable} vào ${cellText(entry)}.`);
                item.append(desc);
            } else {
                const left = { start: entry.start, length: entry.split };
                const right = { start: entry.start + entry.split, length: entry.length - entry.split };
                const splitDesc = el("p");
                setFormal(splitDesc, `split = ${entry.split} · Trái: ${cellText(left)} chứa ${entry.left_variable} · Phải: ${cellText(right)} chứa ${entry.right_variable}.`);
                const reasonDesc = el("p");
                setFormal(reasonDesc, `Theo backpointer của luật trên, ghi nhận ${entry.variable} tại ${cellText(entry)}.`);
                item.append(splitDesc, reasonDesc);
            }
            list.append(item);
        }
        panel.append(list);
    }

    function refresh(all = false) {
        const model = state.model;
        if (!model) return;
        const current = stepAt(model, model.cursor);
        const roles = new Map();
        if (current) {
            roles.set(key(current.start, current.length), "is-target");
            if (current.left) roles.set(key(current.left.start, current.left.length), "is-source-left");
            if (current.right) roles.set(key(current.right.start, current.right.length), "is-source-right");
        }
        const selectedKey = state.selected ? key(state.selected.start, state.selected.length) : null;
        const marked = new Set([...roles.keys(), ...(selectedKey ? [selectedKey] : [])]);
        const dirty = all ? state.buttons.keys() : new Set([...state.marked, ...marked]);
        for (const id of dirty) {
            const button = state.buttons.get(id);
            if (!button) continue;
            const cell = model.byKey.get(id);
            const view = cellView(model, cell.start, cell.length);
            button.className = "cyk-table-cell " + (roles.get(id) || "") +
                (id === selectedKey ? " is-selected" : "") +
                (view.status === "pending" ? " is-pending" : !view.variables.length ? " is-empty" : "");
            const valuesEl = button.querySelector(".cyk-cell-values");
            if (view.status === "pending") valuesEl.textContent = "—";
            else setFormal(valuesEl, setText(view.variables));
            button.querySelector(".cyk-cell-status").textContent = statusText(view.status);
            button.setAttribute("aria-pressed", String(id === selectedKey));
            button.setAttribute("aria-label", `${cellText(view)}, đoạn [${view.start + 1}, ${view.start + view.length}], ${statusText(view.status)}${view.status === "pending" ? "" : ", " + setText(view.variables)}`);
            button.tabIndex = id === selectedKey ? 0 : -1;
        }
        state.marked = marked;
        $("cyk-step-progress").textContent = `Bước ${model.cursor.toLocaleString("vi-VN")}/${model.total.toLocaleString("vi-VN")}`;
        $("cyk-step-prev").disabled = model.cursor === 0;
        $("cyk-step-next").disabled = model.cursor === model.total;
        $("cyk-step-reset").disabled = model.cursor === 0;
        $("cyk-step-finish").disabled = model.cursor === model.total;
        setFormal($("cyk-step-message"), current ?
            `${cellText(current)} · ${current.split === null ? "Xét token “" + model.tokens[current.start] + "”" : "split = " + current.split + "; trái " + cellText(current.left) + ", phải " + cellText(current.right)}. ` +
            (current.entries.length ? `Ghi nhận ${current.entries.length} backpointer: ${sorted(new Set(current.entries.map(entry => entry.variable))).join(", ")}.` :
                "Không có phép thêm biến được ghi nhận tại bước này.") :
            "Chưa xét ô nào. Chọn Tiếp theo để bắt đầu hoặc Xem toàn bộ để xem bảng cuối.");
        renderInspector();
    }

    function selectCell(start, length, focus = false) {
        if (!state.model?.byKey.has(key(start, length))) return;
        state.selected = { start, length };
        refresh();
        if (focus) state.buttons.get(key(start, length)).focus();
    }

    function drawBoard() {
        const model = state.model;
        const board = $("cyk-table-grid");
        board.replaceChildren();
        board.style.gridTemplateColumns = `58px repeat(${2 * model.n}, 52px)`;
        const fragment = document.createDocumentFragment();
        for (let length = model.n; length >= 1; length -= 1) {
            const label = el("span", `l = ${length}`, "cyk-length-label");
            label.style.gridRow = String(model.n - length + 1);
            label.style.gridColumn = "1";
            fragment.append(label);
            for (let start = 0; start <= model.n - length; start += 1) {
                const button = el("button", undefined, "cyk-table-cell");
                const position = cellPlacement(model.n, start, length);
                button.type = "button";
                button.dataset.start = String(start);
                button.dataset.length = String(length);
                button.style.gridRow = String(position.row);
                button.style.gridColumn = `${position.column} / span ${position.span}`;
                button.append(el("span", `T[${start}, ${length}]`, "cyk-cell-coordinate"),
                    el("span", "—", "cyk-cell-values"), el("span", "Chưa xét", "cyk-cell-status"));
                button.addEventListener("click", () => selectCell(start, length));
                button.addEventListener("keydown", event => {
                    let nextStart = start;
                    let nextLength = length;
                    if (event.key === "ArrowLeft") nextStart -= 1;
                    else if (event.key === "ArrowRight") nextStart += 1;
                    else if (event.key === "ArrowUp") {
                        nextLength += 1;
                        nextStart = Math.min(start, model.n - nextLength);
                    } else if (event.key === "ArrowDown") nextLength -= 1;
                    else return;
                    event.preventDefault();
                    selectCell(nextStart, nextLength, true);
                });
                state.buttons.set(key(start, length), button);
                fragment.append(button);
            }
        }
        model.tokens.forEach((token, start) => {
            const label = el("span", `${start + 1}: ${token}`, "cyk-token-label");
            label.style.gridRow = String(model.n + 1);
            label.style.gridColumn = `${2 * start + 2} / span 2`;
            fragment.append(label);
        });
        board.append(fragment);
    }

    function scrollSelectedIntoView() {
        if (!state.selected) return;
        const btn = state.buttons.get(key(state.selected.start, state.selected.length));
        if (btn && typeof btn.scrollIntoView === "function") {
            btn.scrollIntoView({ block: "nearest", inline: "nearest" });
        }
    }
    function advance() {
        if (!state.model?.n) return;
        const step = nextStep(state.model);
        if (step) state.selected = { start: step.start, length: step.length };
        refresh();
        scrollSelectedIntoView();
    }
    function back() {
        if (!state.model?.n) return;
        previousStep(state.model);
        const current = stepAt(state.model, state.model.cursor);
        state.selected = current ? { start: current.start, length: current.length } : { start: 0, length: 1 };
        refresh();
        scrollSelectedIntoView();
    }
    function restart() {
        if (!state.model?.n) return;
        resetModel(state.model);
        state.selected = state.model.n ? { start: 0, length: 1 } : null;
        refresh(true);
        $("cyk-table-viewport").scrollTo(0, 0);
    }
    function finish() {
        if (!state.model?.n) return;
        finishModel(state.model);
        state.selected = state.model.n ? { start: 0, length: state.model.n } : null;
        refresh(true);
    }
    function reset() {
        state.model = null;
        state.selected = null;
        state.buttons.clear();
        state.marked.clear();
        const card = $("cyk-table-card");
        if (!card) return;
        card.hidden = true;
        $("cyk-table-layout").hidden = true;
        $("cyk-table-empty").hidden = true;
        $("cyk-table-empty").textContent = "";
        $("cyk-table-grid").replaceChildren();
        $("cyk-table-grid").style.gridTemplateColumns = "";
        $("cyk-cell-inspector").replaceChildren();
        $("cyk-step-message").textContent = "";
        $("cyk-step-progress").textContent = "Bước 0/0";
        ["prev", "next", "reset", "finish"].forEach(name => { $("cyk-step-" + name).disabled = true; });
        $("cyk-table-viewport").scrollTo(0, 0);
    }
    function render(data) {
        reset();
        $("cyk-table-card").hidden = false;
        try {
            state.model = createModel(data.cyk);
        } catch (_error) {
            $("cyk-table-empty").textContent = "Chưa thể hiển thị bảng: dữ liệu bảng hoặc truy vết CYK chưa hợp lệ.";
            $("cyk-table-empty").hidden = false;
            return;
        }
        if (!state.model.n) {
            $("cyk-table-empty").textContent = "Chuỗi rỗng ε có 0 token nên không tạo bảng tam giác hoặc ô DP. Xem kết luận ở phần giải thích phía trên và cây dẫn xuất bên dưới.";
            $("cyk-table-empty").hidden = false;
            return;
        }
        $("cyk-table-layout").hidden = false;
        state.selected = { start: 0, length: 1 };
        drawBoard();
        refresh(true);
    }

    const api = { render, reset, advance, back, restart, finish, selectCell };
    if (typeof document !== "undefined") {
        host.CYKTableView = api;
        [["next", advance], ["prev", back], ["reset", restart], ["finish", finish]].forEach(([name, action]) => {
            $("cyk-step-" + name)?.addEventListener("click", action);
        });
    }
    if (typeof module !== "undefined") {
        module.exports = { createModel, stepAt, nextStep, previousStep, resetModel,
            finishModel, cellView, cellPlacement };
    }
})(typeof window !== "undefined" ? window : {});
