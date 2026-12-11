"""Kiểm tra metadata và bàn giao cây cho giao diện T19."""
from dataclasses import replace
import json
import pytest
from app import create_app
from app.algorithms.cnf.diagnostics import convert_cfg_text_to_cnf_with_trace
from app.algorithms.cyk import run_cyk_word, buildParseTree
from app.services.parser import parseGrammar
from tests.test_parse_tree import assert_valid_tree, make_result


def test_binary_tree_metadata():
    _, result = make_result("S -> AB\nA -> a\nB -> b", "ab")
    tree = buildParseTree(result)
    data = tree.to_dict()
    assert (data["start"], data["length"], data["split"]) == (0, 2, 1)
    assert data["rule_lhs"] == "S"
    assert data["rule_rhs"] == ["A", "B"]
    assert data["source"] == "binary"
    assert data["is_leaf"] is False
    assert data["alternatives_count"] == 1
    assert data["left_cell"] == {"start": 0, "length": 1, "variable": "A"}
    assert data["right_cell"] == {"start": 1, "length": 1, "variable": "B"}
    left = data["children"][0]
    assert left["rule_lhs"] == "A"
    assert left["rule_rhs"] == ["a"]
    assert left["source"] == "terminal"
    leaf = left["children"][0]
    assert leaf["symbol"] == "a" and leaf["is_leaf"] is True
    assert leaf["rule_rhs"] is None and leaf["alternatives_count"] == 0
    assert json.loads(json.dumps(data)) == data


def test_epsilon_tree_metadata():
    _, result = make_result("S -> a | ε", "ε")
    data = buildParseTree(result).to_dict()
    assert data["start"] is None and data["length"] == 0
    assert data["source"] == "epsilon" and data["rule_rhs"] == []
    assert data["split"] is None
    assert data["left_cell"] is None and data["right_cell"] is None
    assert data["children"][0]["is_leaf"] is True


@pytest.mark.parametrize("terminal", ["id", "num", "+", "*", "(", ")"])
def test_multichar_and_operator_terminal(terminal):
    grammar, result = make_result(f"S -> {terminal}", terminal)
    tree = buildParseTree(result)
    assert tree.terminal_yield() == [terminal]
    assert_valid_tree(tree, grammar)


def test_ambiguity_at_same_split():
    grammar, result = make_result("S -> AB | CD\nA -> a\nC -> a\nB -> b\nD -> b", "ab")
    assert len(result.traces_for(0, 2, "S")) == 2
    assert {e.split for e in result.traces_for(0, 2, "S")} == {1}
    first = buildParseTree(result)
    result.trace[(0, 2, "S")].reverse()
    second = buildParseTree(result)
    assert first.to_dict() == second.to_dict()
    assert first.to_dict()["alternatives_count"] == 2
    assert [c.symbol for c in first.children] == ["A", "B"]
    assert_valid_tree(first, grammar)


@pytest.mark.parametrize("n", [15, 20])
def test_long_skewed_tree(n):
    grammar, result = make_result("S -> AB\nA -> a\nB -> AB | b", "a" * (n - 1) + "b")
    tree = buildParseTree(result)
    assert tree.terminal_yield() == ["a"] * (n - 1) + ["b"]
    depth = 0
    node = tree
    while not node.is_leaf:
        node = node.children[-1]
        depth += 1
    assert depth == n
    assert_valid_tree(tree, grammar)


@pytest.mark.parametrize("word", ["abc", "aabc"])
def test_full_cfg_cnf_cyk_tree(word):
    converted = convert_cfg_text_to_cnf_with_trace("S -> a A B C\nA -> a | ε\nB -> b\nC -> c")
    assert converted.success, converted.errors
    grammar = converted.output_grammar
    result = run_cyk_word(grammar, word)
    assert result.accepted
    tree = buildParseTree(result)
    assert tree.symbol == grammar.start_symbol
    assert tree.terminal_yield() == list(word)
    assert_valid_tree(tree, grammar)


def test_variable_missing_from_cell():
    _, result = make_result("S -> a", "a")
    result.table.cell(0, 1).remove("S")
    with pytest.raises(ValueError, match="không nằm trong ô"):
        buildParseTree(result)


@pytest.mark.parametrize("change", [{"variable": "X"}, {"start": 1}, {"length": 2}])
def test_trace_coordinates_mismatch(change):
    _, result = make_result("S -> a", "a")
    key = (0, 1, "S")
    result.trace[key] = [replace(result.trace[key][0], **change)]
    with pytest.raises(ValueError, match="không khớp"):
        buildParseTree(result)


def test_unknown_trace_source():
    _, result = make_result("S -> a", "a")
    key = (0, 1, "S")
    result.trace[key] = [replace(result.trace[key][0], source="invalid")]
    with pytest.raises(ValueError, match="không được hỗ trợ"):
        buildParseTree(result)


@pytest.mark.parametrize("grammar,word,expected", [
    ("S -> a", "a", "terminal"),
    ("S -> a", "b", None),
    ("S -> a | ε", "ε", "epsilon"),
    ("S -> a A B C\nA -> a | ε\nB -> b\nC -> c", "abc", "binary"),
])
def test_api_returns_parse_tree(grammar, word, expected):
    client = create_app({"TESTING": True}).test_client()
    response = client.post("/api/cyk", json={"grammar": grammar, "word": word})
    assert response.status_code == 200
    data = response.get_json()
    assert data["success"] is True
    assert "parse_tree" in data
    if expected is None:
        assert data["accepted"] is False
        assert data["parse_tree"] is None
    else:
        assert data["accepted"] is True
        assert data["parse_tree"]["source"] == expected
        assert data["parse_tree"]["symbol"] == data["cyk"]["start_symbol"]
