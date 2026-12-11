"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const { annotateTreeWithTraces, layoutTree } = require("../app/static/js/parse-tree.js");

function terminal(variable, symbol, start) {
    return { symbol: variable, start, length: 1, split: null,
        rule_lhs: variable, rule_rhs: [symbol], source: "terminal", alternatives_count: 1,
        is_leaf: false, children: [{ symbol, start, length: 1, source: "token",
            rule_rhs: null, split: null, is_leaf: true, alternatives_count: 0, children: [] }] };
}
function fixture() {
    const root = { symbol: "S", start: 0, length: 2, split: 1,
        rule_rhs: ["A", "B"], source: "binary", alternatives_count: 2,
        children: [terminal("A", "a", 0), terminal("B", "b", 1)] };
    const entries = [
        { source: "binary", split: 1, rule_rhs: ["A", "B"], variable: "S" },
        { source: "binary", split: 1, rule_rhs: ["C", "D"], variable: "S" },
    ];
    return { root, cyk: { table: { tokens: ["a", "b"] },
        trace: [{ start: 0, length: 2, variable: "S", entries }] } };
}

test("Đọc metadata/trace trực tiếp và không thay đổi input", () => {
    const data = fixture();
    const snapshot = JSON.stringify(data);
    const scene = annotateTreeWithTraces(data.root, data.cyk);
    assert.equal(scene.nodes[0].entries.length, 2);
    assert.equal(scene.nodes[0].selectedEntry.rule_rhs[0], "A");
    assert.equal(scene.nodes[0].raw.start, 0);
    assert.equal(scene.nodes[0].children[1].raw.start, 1);
    assert.equal(JSON.stringify(data), snapshot);
});

test("Layout giữ thứ tự trái/phải, cha nằm giữa và cạnh nối đúng", () => {
    const data = fixture();
    const scene = layoutTree(annotateTreeWithTraces(data.root, data.cyk));
    const root = scene.nodes[0];
    assert.equal(scene.nodes.length, 5);
    assert.equal(scene.edges.length, 4);
    assert.ok(root.children[0].x < root.children[1].x);
    assert.equal(root.x, (root.children[0].x + root.children[1].x) / 2);
    for (const edge of scene.edges) assert.ok(edge.parent.y < edge.child.y);
});

test("Epsilon không bị gán ô DP giả", () => {
    const root = { symbol: "S0", start: null, length: 0, source: "epsilon",
        children: [{ symbol: "ε", start: null, length: 0, is_leaf: true, children: [] }] };
    const scene = layoutTree(annotateTreeWithTraces(root, { table: { tokens: [] } }));
    assert.equal(scene.nodes[0].raw.start, null);
    assert.equal(scene.nodes.length, 2);
    assert.ok(scene.nodes[0].x === scene.nodes[1].x);
});

test("Đảo thứ tự trace vẫn xác định đúng backpointer T18 đã chọn", () => {
    const data = fixture();
    data.cyk.trace[0].entries.reverse();
    const scene = annotateTreeWithTraces(data.root, data.cyk);
    assert.deepEqual(scene.nodes[0].selectedEntry.rule_rhs, ["A", "B"]);
});

test("Cây lệch 200 token được layout bằng duyệt lặp", () => {
    const n = 200;
    let root = terminal("B", "b", n - 1);
    for (let start = n - 2; start >= 0; start -= 1) {
        root = { symbol: start === 0 ? "S" : "B", start, length: n - start,
            source: "binary", children: [terminal("A", "a", start), root] };
    }
    const scene = layoutTree(annotateTreeWithTraces(root));
    assert.equal(scene.nodes.length, 3 * n - 1);
    assert.ok(scene.height > 10000);
    assert.ok(scene.width > 10000);
    assert.ok(scene.nodes.every(node => Number.isFinite(node.x) && Number.isFinite(node.y)));
});

test("Nhãn dài có khoảng cách phù hợp và cây null không lỗi", () => {
    const data = fixture();
    data.root.children[0].children[0].symbol = "terminal_name_long";
    const scene = layoutTree(annotateTreeWithTraces(data.root, data.cyk));
    const leaves = scene.nodes.filter(node => !node.children.length);
    assert.ok(leaves[1].x - leaves[0].x > scene.nodeWidth);
    assert.equal(annotateTreeWithTraces(null), null);
    assert.equal(layoutTree(null), null);
});
