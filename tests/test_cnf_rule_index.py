"""Kiểm thử lập chỉ mục luật CNF cho CYK (T11)."""

import copy
import json

import pytest

from app.algorithms.cnf import (
    binarize,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
)
from app.algorithms.cyk import CNFRuleIndex, build_cnf_index, buildCNFIndex
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


def _make_cnf_grammar() -> Grammar:
    return Grammar(
        variables={"S", "X", "A", "B"},
        terminals={"a", "b"},
        productions={
            "S": {("A", "B")},
            "X": {("A", "B")},
            "A": {("a",)},
            "B": {("b",)},
        },
        start_symbol="S",
    )


def test_builds_terminal_index():
    result = buildCNFIndex(_make_cnf_grammar())

    assert isinstance(result, CNFRuleIndex)
    assert result.terminal_index == {
        "a": {"A"},
        "b": {"B"},
    }


def test_pair_can_have_multiple_producers():
    result = buildCNFIndex(_make_cnf_grammar())

    assert result.pair_index == {("A", "B"): {"S", "X"}}


def test_terminal_can_have_multiple_producers():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a"},
        productions={
            "S": {("a",)},
            "A": {("a",)},
            "B": {("a",)},
        },
        start_symbol="S",
    )

    result = buildCNFIndex(grammar)

    assert result.terminal_index["a"] == {"S", "A", "B"}


def test_missing_terminal_and_pair_return_empty_sets():
    result = buildCNFIndex(_make_cnf_grammar())

    assert result.variables_for_terminal("x") == set()
    assert result.variables_for_pair("B", "A") == set()


def test_lookup_returns_copy_instead_of_internal_set():
    result = buildCNFIndex(_make_cnf_grammar())

    found = result.variables_for_terminal("a")
    found.add("MUTATED")

    assert result.terminal_index["a"] == {"A"}


def test_pair_lookup_returns_copy_instead_of_internal_set():
    result = buildCNFIndex(_make_cnf_grammar())

    found = result.variables_for_pair("A", "B")
    found.add("MUTATED")

    assert result.pair_index[("A", "B")] == {"S", "X"}


def test_empty_grammar_creates_empty_indexes():
    result = buildCNFIndex(Grammar())

    assert result.terminal_index == {}
    assert result.pair_index == {}


def test_input_grammar_is_not_modified():
    grammar = _make_cnf_grammar()
    snapshot = copy.deepcopy(grammar)

    buildCNFIndex(grammar)

    assert grammar.to_dict() == snapshot.to_dict()


@pytest.mark.parametrize(
    "grammar,expected_code",
    [
        (
            Grammar(
                variables={"S", "A"},
                terminals={"a"},
                productions={"S": {("A",)}, "A": {("a",)}},
                start_symbol="S",
            ),
            "UNIT_PRODUCTION",
        ),
        (
            Grammar(
                variables={"S", "A", "B", "C"},
                terminals={"a", "b", "c"},
                productions={
                    "S": {("A", "B", "C")},
                    "A": {("a",)},
                    "B": {("b",)},
                    "C": {("c",)},
                },
                start_symbol="S",
            ),
            "LONG_RHS",
        ),
    ],
)
def test_invalid_cnf_is_rejected_with_clear_code(grammar, expected_code):
    with pytest.raises(ValueError, match=expected_code):
        buildCNFIndex(grammar)


def test_start_epsilon_is_valid_but_not_indexed():
    grammar = Grammar(
        variables={"S"},
        terminals=set(),
        productions={"S": {EPSILON}},
        start_symbol="S",
    )

    result = buildCNFIndex(grammar)

    assert result.terminal_index == {}
    assert result.pair_index == {}


def test_start_epsilon_can_coexist_with_indexed_rules():
    grammar = Grammar(
        variables={"S0", "A", "B"},
        terminals={"a", "b"},
        productions={
            "S0": {EPSILON, ("A", "B")},
            "A": {("a",)},
            "B": {("b",)},
        },
        start_symbol="S0",
    )

    result = buildCNFIndex(grammar)

    assert result.terminal_index == {"a": {"A"}, "b": {"B"}}
    assert result.pair_index == {("A", "B"): {"S0"}}


def test_multichar_terminal_is_one_index_key():
    grammar = Grammar(
        variables={"S"},
        terminals={"id"},
        productions={"S": {("id",)}},
        start_symbol="S",
    )

    result = buildCNFIndex(grammar)

    assert result.terminal_index == {"id": {"S"}}


def test_duplicate_rules_do_not_duplicate_index_members():
    grammar = _make_cnf_grammar()
    grammar.add_production("A", ("a",))
    grammar.add_production("S", ("A", "B"))

    result = buildCNFIndex(grammar)

    assert result.terminal_index["a"] == {"A"}
    assert result.pair_index[("A", "B")] == {"S", "X"}


def test_to_dict_is_deterministic_and_json_serializable():
    result = buildCNFIndex(_make_cnf_grammar())

    payload = json.loads(json.dumps(result.to_dict()))

    assert payload == {
        "terminal_index": {"a": ["A"], "b": ["B"]},
        "pair_index": [
            {"left": "A", "right": "B", "variables": ["S", "X"]},
        ],
    }


@pytest.mark.parametrize("bad_input", [None, "S -> a", 123, {}, []])
def test_invalid_input_type_raises_type_error(bad_input):
    with pytest.raises(TypeError, match="Grammar"):
        buildCNFIndex(bad_input)


def test_snake_case_and_camel_case_are_same_function():
    assert buildCNFIndex is build_cnf_index


def test_sheet_style_index_aliases_are_available():
    result = buildCNFIndex(_make_cnf_grammar())

    assert result.terminalIndex is result.terminal_index
    assert result.pairIndex is result.pair_index


def test_integrates_with_full_cfg_to_cnf_pipeline():
    parsed = parseGrammar(
        "S -> a S b | A\n"
        "A -> B | ε\n"
        "B -> id"
    )
    assert parsed.grammar is not None

    grammar = removeEpsilon(parsed.grammar).grammar
    grammar = removeUnit(grammar).grammar
    grammar = removeUseless(grammar).grammar
    grammar = replaceTerminals(grammar).grammar
    grammar = binarize(grammar).grammar

    result = buildCNFIndex(grammar)

    assert result.terminal_index
    assert result.pair_index
    assert result.variables_for_terminal("id")


def test_reports_multiple_cnf_violation_codes_together():
    grammar = Grammar(
        variables={"S", "A"},
        terminals={"a"},
        productions={
            "S": {("A",), ("a", "A")},
            "A": {EPSILON, ("a",)},
        },
        start_symbol="S",
    )

    with pytest.raises(ValueError) as exc_info:
        buildCNFIndex(grammar)

    message = str(exc_info.value)
    assert "UNIT_PRODUCTION" in message
    assert "TERMINAL_IN_BINARY" in message
    assert "EPSILON_NOT_START" in message
