"""Kiểm thử dựng cây dẫn xuất từ backpointer CYK (T18)."""

import copy
from dataclasses import replace

import pytest

from app.algorithms.cyk.core import run_cyk_word
from app.algorithms.cyk.parse_tree import (
    ParseTreeNode,
    build_parse_tree,
    buildParseTree,
)
from app.services.parser import parseGrammar


def make_result(grammar_text, word):
    """Parse grammar CNF và chạy CYK cho một chuỗi."""
    parsed = parseGrammar(grammar_text)
    assert parsed.success, parsed.errors
    assert parsed.grammar is not None

    grammar = parsed.grammar
    return grammar, run_cyk_word(grammar, word)


def assert_valid_tree(node, grammar):
    """Kiểm tra các nút và luật sinh trên toàn bộ cây."""
    if node.is_leaf:
        assert node.symbol in grammar.terminals or node.symbol == "ε"
        return

    assert node.symbol in grammar.variables

    rhs = tuple(child.symbol for child in node.children)
    if rhs == ("ε",):
        assert node.symbol == grammar.start_symbol
        assert () in grammar.get_productions(node.symbol)
    else:
        assert rhs in grammar.get_productions(node.symbol)

    for child in node.children:
        assert_valid_tree(child, grammar)


def test_single_terminal_tree():
    grammar, result = make_result("S -> a", "a")

    tree = buildParseTree(result)

    assert tree is not None
    data = tree.to_dict()
    assert data["symbol"] == "S"
    assert len(data["children"]) == 1
    assert data["children"][0]["symbol"] == "a"
    assert data["children"][0]["children"] == []
    assert tree.terminal_yield() == ["a"]
    assert_valid_tree(tree, grammar)


def test_binary_tree_preserves_child_order():
    grammar, result = make_result(
        "S -> AB\nA -> a\nB -> b",
        "ab",
    )

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.symbol == "S"
    assert [child.symbol for child in tree.children] == ["A", "B"]
    assert tree.terminal_yield() == ["a", "b"]
    assert_valid_tree(tree, grammar)


def test_epsilon_tree_has_one_epsilon_leaf():
    grammar, result = make_result("S -> a | ε", "ε")

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.symbol == "S"
    assert len(tree.children) == 1
    assert tree.children[0].symbol == "ε"
    assert tree.children[0].is_leaf
    assert tree.terminal_yield() == []
    assert_valid_tree(tree, grammar)


@pytest.mark.parametrize("word", ["aa", "b", "ε"])
def test_rejected_word_has_no_tree(word):
    _, result = make_result(
        "S -> AB\nA -> a\nB -> b",
        word,
    )

    assert result.accepted is False
    assert buildParseTree(result) is None


def test_deep_tree():
    grammar, result = make_result(
        "S -> AB\nA -> a\nB -> AC\nC -> AD\nD -> d",
        "aaad",
    )

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.terminal_yield() == ["a", "a", "a", "d"]

    # Kiểm tra nhánh sâu S -> B -> C -> D -> d.
    b_node = tree.children[1]
    c_node = b_node.children[1]
    d_node = c_node.children[1]

    assert b_node.symbol == "B"
    assert c_node.symbol == "C"
    assert d_node.symbol == "D"
    assert d_node.children[0].symbol == "d"
    assert_valid_tree(tree, grammar)


def test_split_in_substring_with_nonzero_start():
    grammar, result = make_result(
        "S -> AB\nA -> a\nB -> CD\nC -> b\nD -> c",
        "abc",
    )

    # B nằm ở start=1, length=2; split=1 là độ dài phần trái.
    entries = result.traces_for(1, 2, "B")
    assert entries[0].split == 1

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.terminal_yield() == ["a", "b", "c"]
    b_node = tree.children[1]
    assert [child.symbol for child in b_node.children] == ["C", "D"]
    assert_valid_tree(tree, grammar)


def test_ambiguous_grammar_with_multiple_splits():
    grammar, result = make_result("S -> SS | a", "aaaa")

    # Ô gốc có ba cách chia: 1+3, 2+2 và 3+1.
    entries = result.traces_for(0, 4, "S")
    assert {entry.split for entry in entries} == {1, 2, 3}

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.terminal_yield() == ["a"] * 4
    assert_valid_tree(tree, grammar)


def test_tree_choice_is_deterministic_when_trace_order_changes():
    grammar, result = make_result("S -> SS | a", "aaaa")
    reordered = copy.deepcopy(result)

    # Đảo thứ tự lưu trữ; traces_for() vẫn sắp xếp xác định.
    for entries in reordered.trace.values():
        entries.reverse()

    first = buildParseTree(result)
    second = buildParseTree(reordered)

    assert first is not None
    assert second is not None
    assert first.to_dict() == second.to_dict()
    assert_valid_tree(first, grammar)
    assert_valid_tree(second, grammar)


def test_build_tree_does_not_mutate_cyk_result():
    _, result = make_result("S -> SS | a", "aaaa")
    snapshot = copy.deepcopy(result)

    tree = buildParseTree(result)

    assert tree is not None
    assert result == snapshot

    # Cây kết quả phải độc lập với dữ liệu CYK đầu vào.
    tree.children.clear()
    assert result == snapshot


def test_uses_actual_start_symbol():
    grammar, result = make_result(
        "S0 -> AB\nA -> a\nB -> b",
        "ab",
    )

    tree = buildParseTree(result)

    assert tree is not None
    assert tree.symbol == "S0"
    assert tree.terminal_yield() == ["a", "b"]
    assert_valid_tree(tree, grammar)


@pytest.mark.parametrize("bad_input", [None, "Accepted", {}, 123])
def test_invalid_input_type(bad_input):
    with pytest.raises(TypeError):
        buildParseTree(bad_input)


def test_missing_backpointer_raises_error():
    _, result = make_result(
        "S -> AB\nA -> a\nB -> b",
        "ab",
    )
    result.trace.pop((0, 2, "S"))

    with pytest.raises(ValueError, match="Thiếu backpointer"):
        buildParseTree(result)


@pytest.mark.parametrize("bad_split", [0, 2, True])
def test_invalid_binary_split_raises_error(bad_split):
    _, result = make_result(
        "S -> AB\nA -> a\nB -> b",
        "ab",
    )

    key = (0, 2, "S")
    entry = result.trace[key][0]
    result.trace[key] = [replace(entry, split=bad_split)]

    with pytest.raises(ValueError, match="nhị phân"):
        buildParseTree(result)


@pytest.mark.parametrize("bad_token", ["b", None])
def test_invalid_terminal_token_raises_error(bad_token):
    _, result = make_result("S -> a", "a")

    key = (0, 1, "S")
    entry = result.trace[key][0]
    result.trace[key] = [replace(entry, token=bad_token)]

    with pytest.raises(ValueError, match="terminal"):
        buildParseTree(result)


def test_alias_and_json_serialization():
    import json

    _, result = make_result("S -> a", "a")
    tree = buildParseTree(result)

    assert buildParseTree is build_parse_tree
    assert isinstance(tree, ParseTreeNode)
    assert json.loads(json.dumps(tree.to_dict())) == tree.to_dict()

def test_leaf_yield_mismatch_raises_error(monkeypatch):
    """Giả lập lỗi thu thập lá để kiểm tra nhánh bảo vệ cuối."""
    _, result = make_result("S -> a", "a")

    def incorrect_yield(self):
        return ["b"]

    monkeypatch.setattr(
        ParseTreeNode,
        "terminal_yield",
        incorrect_yield,
    )

    with pytest.raises(
        ValueError,
        match="Chuỗi lá của cây không khớp",
    ):
        buildParseTree(result)
