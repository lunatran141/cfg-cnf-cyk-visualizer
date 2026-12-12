"use strict";

(function (host) {
    const NS = "http://www.w3.org/2000/svg";
    const REJECTION_REASON_LABELS = {
        INPUT_ERROR: "Dữ liệu đầu vào chưa hợp lệ",
        EMPTY_STRING_NOT_ACCEPTED: "Văn phạm không sinh chuỗi rỗng",
        UNKNOWN_TERMINAL: "Ký hiệu không thuộc bảng chữ cái",
        NO_TERMINAL_PRODUCER: "Ký hiệu không có luật sinh",
        EMPTY_BASE_CELL: "Ô cơ sở không có biến",
        NO_VALID_COMBINATION: "Không có cách kết hợp hợp lệ",
        START_SYMBOL_MISSING: "Ô đích thiếu ký hiệu bắt đầu",
        REJECTED: "Không thể dẫn xuất chuỗi",
    };
    const SOURCE_LABELS = {
        binary: "Luật nhị phân (A → BC)",
        terminal: "Luật kết thúc (A → a)",
        epsilon: "Luật rỗng (S → ε)",
        token: "Ký hiệu kết thúc (lá)",
    };
    const SYMBOL_SUBSCRIPT_RE =
        /(^|[^A-Za-z0-9_])(?:([A-Z][0-9]*)((?:_[A-Z0-9]+)+)('*)|([A-Z])([0-9]+)('*))(?![A-Za-z0-9_])/g;

    function normalizeArrows(text) {
        return String(text).replace(/\s->\s/g, " → ");
    }

    function renderFormalText(element, rawText) {
        element.textContent = "";
        if (rawText === null || rawText === undefined || rawText === "") return;
        const text = normalizeArrows(rawText);
        const fragment = document.createDocumentFragment();
        let lastIndex = 0;
        SYMBOL_SUBSCRIPT_RE.lastIndex = 0;
        let match = SYMBOL_SUBSCRIPT_RE.exec(text);
        while (match !== null) {
            const [fullMatch, prefix, underBase, underRest, underPrime, numBase, numDigits, numPrime] = match;
            const matchStart = match.index;
            if (matchStart > lastIndex) {
                fragment.appendChild(document.createTextNode(text.slice(lastIndex, matchStart)));
            }
            if (prefix) {
                fragment.appendChild(document.createTextNode(prefix));
            }
            const base = underBase || numBase;
            const subText = underRest
                ? underRest.slice(1).replace(/_/g, "").toLowerCase()
                : numDigits;
            const primes = underPrime || numPrime || "";
            fragment.appendChild(document.createTextNode(base));
            const sub = document.createElement("sub");
            sub.className = "sym-sub";
            sub.textContent = subText;
            fragment.appendChild(sub);
            if (primes) {
                fragment.appendChild(document.createTextNode(primes));
            }
            lastIndex = matchStart + fullMatch.length;
            match = SYMBOL_SUBSCRIPT_RE.exec(text);
        }
        if (lastIndex < text.length) {
            fragment.appendChild(document.createTextNode(text.slice(lastIndex)));
        }
        element.appendChild(fragment);
    }

    function renderSvgSymbol(textEl, symbol) {
        textEl.textContent = "";
        const chars = Array.from(String(symbol || ""));
        const label = chars.length > 22 ? chars.slice(0, 21).join("") + "…" : String(symbol || "");
        SYMBOL_SUBSCRIPT_RE.lastIndex = 0;
        const match = SYMBOL_SUBSCRIPT_RE.exec(label);
        if (!match || match.index !== 0 || match[0] !== label) {
            textEl.textContent = label;
            return;
        }
        const [, prefix, underBase, underRest, underPrime, numBase, numDigits, numPrime] = match;
        const base = (prefix || "") + (underBase || numBase);
        const subText = underRest
            ? underRest.slice(1).replace(/_/g, "").toLowerCase()
            : numDigits;
        const primes = underPrime || numPrime || "";
        textEl.appendChild(document.createTextNode(base));
        const tspan = svgEl("tspan", { "baseline-shift": "sub", "font-size": "0.72em" });
        tspan.textContent = subText;
        textEl.appendChild(tspan);
        if (primes) {
            textEl.appendChild(document.createTextNode(primes));
        }
    }

    function formatRejectionMessage(reason, tokenCount) {
        if (reason.code === "EMPTY_BASE_CELL" &&
            Array.isArray(reason.details?.empty_base_positions) &&
            reason.details.empty_base_positions.length) {
            const parts = reason.details.empty_base_positions.map(item =>
                `vị trí ${item.index + 1} ('${item.token}') tại ô T[${item.index}, 1]`);
            const count = reason.details.empty_base_positions.length;
            const spanText = Number.isInteger(tokenCount) && tokenCount > 0 ? `T[0, ${tokenCount}]` : "ô đích";
            return `Hàng cơ sở (độ dài 1) có ${count} ô rỗng tại: ${parts.join(", ")}, nên không thể ghép lên ${spanText}.`;
        }
        return reason.message || "";
    }

    const key = (start, length, symbol) => JSON.stringify([start, length, symbol]);
    const rhsText = (rhs) => Array.isArray(rhs) ? (rhs.length ? rhs.join(" ") : "ε") : "—";
    const production = (node) => node.rule_rhs === null || node.rule_rhs === undefined
        ? "Không có luật tại nút lá"
        : (node.rule_lhs || node.symbol) + " → " + rhsText(node.rule_rhs);

    function cellText(cell) {
        if (!cell) return "—";
        const start = Array.isArray(cell) ? cell[0] : cell.start;
        const length = Array.isArray(cell) ? cell[1] : cell.length;
        return "T[" + start + ", " + length + "]" +
            (!Array.isArray(cell) && cell.variable ? " · " + cell.variable : "");
    }

    function annotateTreeWithTraces(tree, cyk = {}) {
        if (!tree) return null;
        const trace = new Map((cyk.trace || []).map(item =>
            [key(item.start, item.length, item.variable), item.entries || []]));
        const nodes = [];
        const stack = [{ raw: tree, parent: null, depth: 0 }];
        while (stack.length) {
            const item = stack.pop();
            const raw = item.raw;
            const node = { ...item, id: "tree-node-" + nodes.length, children: [] };
            node.entries = raw.source === "binary" || raw.source === "terminal"
                ? trace.get(key(raw.start, raw.length, raw.symbol)) || [] : [];
            node.selectedEntry = node.entries.find(entry =>
                entry.source === raw.source && entry.split === raw.split &&
                JSON.stringify(entry.rule_rhs) === JSON.stringify(raw.rule_rhs));
            // Terminal trace split có thể null; vẫn dùng metadata T18 làm nguồn chính.
            nodes.push(node);
            if (item.parent) item.parent.children.push(node);
            const children = raw.children || [];
            for (let i = children.length - 1; i >= 0; i -= 1) {
                stack.push({ raw: children[i], parent: node, depth: item.depth + 1 });
            }
        }
        return { nodes, tokens: cyk.table?.tokens || [], trace };
    }

    function layoutTree(scene) {
        if (!scene) return null;
        const widest = Math.max(...scene.nodes.map(n => Math.min(22, Array.from(n.raw.symbol).length)));
        const nodeWidth = Math.max(68, widest * 9 + 30);
        const step = nodeWidth + 36;
        let leaf = 0;
        let depth = 0;
        for (const node of scene.nodes) {
            node.y = 42 + node.depth * 88;
            depth = Math.max(depth, node.depth);
            if (!node.children.length) node.x = 40 + nodeWidth / 2 + leaf++ * step;
        }
        for (let i = scene.nodes.length - 1; i >= 0; i -= 1) {
            const node = scene.nodes[i];
            if (node.children.length) {
                node.x = (node.children[0].x + node.children[node.children.length - 1].x) / 2;
            }
        }
        return { ...scene, nodeWidth,
            width: Math.max(240, leaf * step + 44),
            height: 88 * depth + 92,
            edges: scene.nodes.flatMap(parent => parent.children.map(child => ({ parent, child }))) };
    }

    const state = { scene: null, zoom: 1 };
    const $ = (id) => document.getElementById(id);
    function el(tag, text, className) {
        const element = document.createElement(tag);
        if (text !== undefined) element.textContent = String(text);
        if (className) element.className = className;
        return element;
    }
    function svgEl(tag, attrs = {}) {
        const element = document.createElementNS(NS, tag);
        Object.entries(attrs).forEach(([name, value]) => element.setAttribute(name, String(value)));
        return element;
    }
    function fact(list, name, value, formatted = false) {
        const dd = el("dd");
        if (value === null || value === undefined) {
            dd.textContent = "—";
        } else if (formatted) {
            renderFormalText(dd, String(value));
        } else {
            dd.textContent = String(value);
        }
        list.append(el("dt", name), dd);
    }
    function statItem(name, value, formatted = false) {
        const box = el("div", undefined, "t19-stat");
        const dd = el("dd");
        if (value === null || value === undefined) {
            dd.textContent = "—";
        } else if (formatted) {
            renderFormalText(dd, String(value));
        } else {
            dd.textContent = String(value);
        }
        box.append(el("dt", name), dd);
        return box;
    }

    function renderExplanation(data) {
        const model = data.explanation || {};
        const card = $("cyk-card");
        card.hidden = false;
        card.classList.remove("is-pending", "is-warning", "is-accepted", "is-rejected");
        if (typeof model.accepted === "boolean") {
            card.classList.add(model.accepted ? "is-accepted" : "is-rejected");
        }
        const badge = $("cyk-membership-badge");
        badge.textContent = model.membership || data.membership || "Chưa có kết luận";
        badge.className = "t19-badge " + (model.accepted === true ? "accepted" :
            model.accepted === false ? "rejected" : "");
        $("cyk-ambiguity-badge").hidden = model.is_ambiguous !== true;
        renderFormalText($("cyk-status-message"), model.summary || data.cyk_message || "");
        const details = $("cyk-explanation-details");
        details.replaceChildren();
        const facts = el("dl", undefined, "t19-facts-grid");
        facts.append(
            statItem("Ký hiệu bắt đầu", model.start_symbol, true),
            statItem("Biến tại ô đích", (model.top_cell_variables || []).join(", ") || "∅", true),
            statItem("Lựa chọn trực tiếp tại gốc", model.root_derivation_count),
            statItem("Tổng số cây dẫn xuất", model.total_derivation_count),
        );
        details.append(facts);
        if (model.is_ambiguous === true) {
            details.append(el("p", "Văn phạm mơ hồ: đang hiển thị một cây do hệ thống chọn. " +
                "Chọn nút có viền vàng trên cây để xem các backpointer khác.", "t19-callout"));
        }
        const reasons = model.accepted === false ? model.rejection_reasons || [] : [];
        if (reasons.length) {
            const list = el("ul", undefined, "t19-reasons");
            const tokenCount = Array.isArray(model.tokens) ? model.tokens.length : data.cyk?.table?.size;
            reasons.forEach(reason => {
                const item = el("li");
                const label = el("strong",
                    REJECTION_REASON_LABELS[reason.code] || "Không thể dẫn xuất chuỗi");
                label.title = reason.code || "";
                const msg = el("p");
                renderFormalText(msg, formatRejectionMessage(reason, tokenCount));
                item.append(label, msg);
                list.append(item);
            });
            details.append(list);
        }
        if ((model.primary_splits || []).length) {
            const box = el("details", undefined, "t19-splits");
            box.append(el("summary", "Luật và điểm chia tại ô đích"));
            const list = el("ul");
            model.primary_splits.forEach(split => {
                const item = el("li");
                const ruleEl = el("strong");
                renderFormalText(ruleEl, split.rule || production({
                    symbol: split.variable, rule_rhs: split.rule_rhs
                }));
                item.append(ruleEl);
                if (split.source === "binary") {
                    const desc = el("p");
                    renderFormalText(desc, "split = " + split.split + " · Trái: " +
                        cellText(split.left_cell) + " → " + rhsText(split.left_substring) +
                        " · Phải: " + cellText(split.right_cell) + " → " +
                        rhsText(split.right_substring));
                    item.append(desc);
                }
                list.append(item);
            });
            box.append(list);
            details.append(box);
        }
        const complexity = data.complexity || model.complexity || {};
        const stats = $("cyk-complexity-box");
        stats.replaceChildren();
        [
            ["Số token", "n"], ["Số luật", "production_count"], ["Số biến", "variable_count"],
            ["Số terminal", "terminal_count"], ["Số ô", "table_cells"],
            ["Ô khác rỗng", "non_empty_cells"], ["Điểm chia đã thử", "split_evaluations"],
            ["Phép kết hợp", "combination_checks"], ["Backpointer", "trace_entries_count"],
            ["Phép toán ước lượng", "estimated_operations"],
            ["Thời gian lý thuyết", "theoretical_time"], ["Bộ nhớ lý thuyết", "theoretical_space"]
        ].forEach(([name, field]) => fact(stats, name, complexity[field]));
    }

    function setZoom(value) {
        state.zoom = Math.max(0.25, Math.min(1.8, value));
        $("tree-zoom-label").textContent = Math.round(state.zoom * 100) + "%";
        $("tree-zoom-out").disabled = !state.scene || state.zoom <= 0.25;
        $("tree-zoom-in").disabled = !state.scene || state.zoom >= 1.8;
        $("tree-zoom-reset").disabled = !state.scene;
        if (state.scene) {
            $("parse-tree-svg").style.width = Math.round(state.scene.width * state.zoom) + "px";
            $("parse-tree-svg").style.height = Math.round(state.scene.height * state.zoom) + "px";
        }
    }
    function fit() {
        if (!state.scene) return;

        const viewport = $("parse-tree-viewport");
        const available = viewport.clientWidth - 24;
        if (available <= 0) return;

        const rawZoom = available / state.scene.width;
        const minAutoZoom = viewport.clientWidth <= 500 ? 0.65 : 0.25;
        setZoom(Math.max(minAutoZoom, Math.min(1, rawZoom)));
        viewport.scrollTo(0, 0);
    }

    function selectNode(id) {
        const scene = state.scene;
        if (!scene) return;
        const node = scene.nodes.find(item => item.id === id);
        if (!node) return;
        $("parse-tree-svg").querySelectorAll("[data-node-id]").forEach(group => {
            const selected = group.dataset.nodeId === id;
            group.classList.toggle("is-selected", selected);
            group.setAttribute("aria-pressed", String(selected));
        });
        $("parse-tree-svg").querySelectorAll("[data-parent]").forEach(edge => {
            edge.classList.toggle("is-selected", edge.dataset.parent === id);
        });
        const inspector = $("parse-tree-inspector");
        const heading = el("h4");
        renderFormalText(heading, "Nút đang chọn: " + node.raw.symbol);
        inspector.replaceChildren(heading);
        const values = el("dl", undefined, "t19-facts");
        const raw = node.raw;
        const hasPosition = Number.isInteger(raw.start) && raw.start >= 0 &&
            Number.isInteger(raw.length) && raw.length > 0;
        const isEpsilon = raw.start == null && raw.length === 0;

        fact(values, "Nguồn", SOURCE_LABELS[raw.source] || raw.source, true);
        fact(values, "Ô CYK (start, length)", hasPosition ? cellText(raw) :
            isEpsilon ? "Không có ô DP cho ε" : "Chưa có tọa độ CYK");
        fact(values, "Đoạn con [i, j] (đánh số từ 1)", hasPosition ?
            "[" + (raw.start + 1) + ", " + (raw.start + raw.length) + "]" :
            isEpsilon ? "Chuỗi rỗng" : "Chưa có thông tin đoạn");
        fact(values, "Chuỗi con", isEpsilon ? "ε" : hasPosition ?
            scene.tokens.slice(raw.start, raw.start + raw.length).join(" ") :
            "Chưa có dữ liệu chuỗi con");
        fact(values, "Production được chọn", production(raw), true);
        if (raw.source === "token" && node.parent) {
            fact(values, "Production ở nút cha", production(node.parent.raw), true);
        }
        fact(values, "split (độ dài trái)", raw.split);
        fact(values, "Ô trái", cellText(raw.left_cell), true);
        fact(values, "Ô phải", cellText(raw.right_cell), true);
        fact(values, "Lựa chọn trực tiếp", raw.alternatives_count);
        inspector.append(values);
        if (node.entries.length) {
            const box = el("details", undefined, "t19-alternatives");
            box.open = node.entries.length > 1;
            box.append(el("summary", "Danh sách backpointer (" + node.entries.length + ")"));
            const list = el("ul");
            node.entries.forEach(entry => {
                const chosen = entry === node.selectedEntry;
                const item = el("li");
                renderFormalText(item, (chosen ? "Đang dùng: " : "Lựa chọn khác: ") +
                    entry.variable + " → " + rhsText(entry.rule_rhs) +
                    (entry.source === "binary" ? " · split = " + entry.split +
                        " · " + cellText([entry.start, entry.split]) +
                        " / " + cellText([entry.start + entry.split, entry.length - entry.split]) : ""));
                if (chosen) item.className = "t19-chosen";
                list.append(item);
            });
            box.append(list);
            inspector.append(box);
        }
    }

    function renderTreeSvg(scene) {
        const svg = $("parse-tree-svg");
        svg.replaceChildren();
        svg.setAttribute("viewBox", "0 0 " + scene.width + " " + scene.height);
        svg.setAttribute("aria-label", "Cây dẫn xuất CNF; chọn nút để xem production và backpointer");
        const edgeLayer = svgEl("g", { "aria-hidden": "true" });
        scene.edges.forEach(({ parent, child }) => {
            edgeLayer.append(svgEl("path", {
                d: "M " + parent.x + " " + (parent.y + 19) + " L " + child.x + " " + (child.y - 19),
                class: "tree-edge", "data-parent": parent.id
            }));
        });
        svg.append(edgeLayer);
        scene.nodes.forEach(node => {
            const raw = node.raw;
            const group = svgEl("g", {
                transform: "translate(" + node.x + "," + node.y + ")",
                class: "tree-node" + (!node.parent ? " is-root" : "") +
                    (raw.is_leaf ? " is-leaf" : "") +
                    (raw.alternatives_count > 1 ? " is-ambiguous" : ""),
                role: "button", tabindex: "0", "aria-pressed": "false",
                "aria-label": raw.symbol + " · " + production(raw), "data-node-id": node.id
            });
            const title = svgEl("title");
            title.textContent = raw.symbol + " · " + production(raw);
            group.append(title, svgEl("rect", {
                x: -scene.nodeWidth / 2, y: -19, width: scene.nodeWidth, height: 38, rx: 10
            }));
            const text = svgEl("text", { "text-anchor": "middle", "dominant-baseline": "central" });
            renderSvgSymbol(text, raw.symbol);
            group.append(text);
            group.addEventListener("click", () => selectNode(node.id));
            group.addEventListener("keydown", event => {
                if (event.key === "Enter" || event.key === " ") {
                    event.preventDefault();
                    selectNode(node.id);
                }
            });
            svg.append(group);
        });
        selectNode(scene.nodes[0].id);
        setZoom(1);
        requestAnimationFrame(() => { if (state.scene === scene) fit(); });
    }

    function reset() {
        state.scene = null;
        $("parse-tree-svg").replaceChildren();
        $("parse-tree-svg").removeAttribute("viewBox");
        $("parse-tree-svg").style.width = "";
        $("parse-tree-svg").style.height = "";
        $("parse-tree-inspector").replaceChildren();
        $("parse-tree-card").hidden = true;
        $("parse-tree-layout").hidden = true;
        $("parse-tree-empty").hidden = true;
        $("parse-tree-empty").textContent = "";
        $("cyk-card").hidden = true;
        $("cyk-membership-badge").textContent = "";
        $("cyk-ambiguity-badge").hidden = true;
        $("cyk-status-message").textContent = "";
        $("cyk-explanation-details").replaceChildren();
        $("cyk-complexity-box").replaceChildren();
        $("parse-tree-viewport").scrollTo(0, 0);
        setZoom(1);
    }
    function render(data) {
        reset();
        renderExplanation(data);
        $("parse-tree-card").hidden = false;
        if (!data.parse_tree) {
            $("parse-tree-empty").hidden = false;
            $("parse-tree-empty").textContent = data.explanation?.accepted === false
                ? "Không có cây phân tích cho chuỗi bị từ chối. Xem nguyên nhân ở phần giải thích."
                : "Phản hồi chưa có dữ liệu cây phân tích.";
            return;
        }
        $("parse-tree-layout").hidden = false;
        state.scene = layoutTree(annotateTreeWithTraces(data.parse_tree, data.cyk));
        renderTreeSvg(state.scene);
    }

    const api = { render, renderExplanation, reset, selectNode,
        annotateTreeWithTraces, layoutTree, fit, setZoom };
    if (typeof document !== "undefined") {
        host.FormalText = { render: renderFormalText };
        host.ParseTreeView = api;
        $("tree-zoom-out").addEventListener("click", () => setZoom(state.zoom - 0.1));
        $("tree-zoom-in").addEventListener("click", () => setZoom(state.zoom + 0.1));
        $("tree-zoom-reset").addEventListener("click", fit);
    }
    if (typeof module !== "undefined") module.exports = { annotateTreeWithTraces, layoutTree };
})(typeof window !== "undefined" ? window : {});
