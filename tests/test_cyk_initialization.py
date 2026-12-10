"""Kiểm thử khởi tạo bảng và trace CYK (T13)."""

import copy
import json

import pytest

from app.algorithms.cyk import (
    CYKInitResult,
    CYKTable,
    CYKTraceEntry,
    initCYK,
    initialize_cyk,
)
from app.models.grammar import EPSILON, Grammar


def _classic_cnf() -> Grammar:
    return Grammar(
        variables={"S", "A", "B", "C"},
        terminals={"a", "b"},
        productions={
            "S": {("A", "B"), ("B", "C")},
            "A": {("B", "A"), ("a",)},
            "B": {("C", "C"), ("b",)},
            "C": {("A", "B"), ("a",)},
        },
        start_symbol="S",
    )


def test_creates_triangular_table_shape():
    result = initialize_cyk(_classic_cnf(), ["b", "a", "a", "b", "a"])

    assert isinstance(result, CYKInitResult)
    assert result.table.size == 5
    assert [len(row) for row in result.table.rows] == [5, 4, 3, 2, 1]


def test_initializes_base_row_from_terminal_index():
    result = initCYK(_classic_cnf(), ["b", "a", "a", "b", "a"])

    assert [result.table.cell(i, 1) for i in range(5)] == [
        {"B"},
        {"A", "C"},
        {"A", "C"},
        {"B"},
        {"A", "C"},
    ]


def test_non_base_rows_remain_empty_for_t14():
    result = initialize_cyk(_classic_cnf(), ["b", "a", "a"])

    assert result.table.cell(0, 2) == set()
    assert result.table.cell(1, 2) == set()
    assert result.table.cell(0, 3) == set()


def test_multiple_variables_for_one_terminal_have_separate_traces():
    result = initialize_cyk(_classic_cnf(), ["a"])

    assert result.table.cell(0, 1) == {"A", "C"}
    assert result.traces_for(0, 1, "A")[0].rule_lhs == "A"
    assert result.traces_for(0, 1, "C")[0].rule_rhs == ("a",)


def test_terminal_trace_contains_rule_position_and_source():
    result = initialize_cyk(_classic_cnf(), ["b"])

    trace = result.traces_for(0, 1, "B")
    assert trace == (
        CYKTraceEntry(
            variable="B",
            rule_rhs=("b",),
            start=0,
            length=1,
            source="terminal",
            token="b",
        ),
    )
    assert trace[0].split is None
    assert trace[0].left_variable is None
    assert trace[0].right_variable is None


def test_repeated_tokens_get_independent_cells_and_trace_positions():
    result = initialize_cyk(_classic_cnf(), ["a", "a"])

    result.table.cell(0, 1).add("LOCAL")

    assert "LOCAL" not in result.table.cell(1, 1)
    assert result.traces_for(0, 1, "A")[0].start == 0
    assert result.traces_for(1, 1, "A")[0].start == 1


def test_empty_word_returns_empty_table_and_trace():
    grammar = Grammar(
        variables={"S"},
        terminals=set(),
        productions={"S": {EPSILON}},
        start_symbol="S",
    )

    result = initialize_cyk(grammar, [])

    assert result.table.size == 0
    assert result.table.rows == []
    assert result.trace == {}
    assert result.unknown_tokens == ()


def test_unknown_terminal_leaves_cell_empty_and_is_reported():
    result = initialize_cyk(_classic_cnf(), ["b", "x", "x"])

    assert result.table.cell(0, 1) == {"B"}
    assert result.table.cell(1, 1) == set()
    assert result.table.cell(2, 1) == set()
    assert result.unknown_tokens == ("x", "x")
    assert result.traces_for(1, 1, "A") == ()


def test_multichar_terminal_is_treated_as_one_token():
    grammar = Grammar(
        variables={"S"},
        terminals={"id"},
        productions={"S": {("id",)}},
        start_symbol="S",
    )

    result = initialize_cyk(grammar, ["id"])

    assert result.table.size == 1
    assert result.table.cell(0, 1) == {"S"}


def test_invalid_cnf_is_rejected_by_t11_validation():
    grammar = Grammar(
        variables={"S", "A"},
        terminals={"a"},
        productions={"S": {("A",)}, "A": {("a",)}},
        start_symbol="S",
    )

    with pytest.raises(ValueError, match="UNIT_PRODUCTION"):
        initialize_cyk(grammar, ["a"])


def test_inputs_are_not_modified():
    grammar = _classic_cnf()
    tokens = ["b", "a"]
    grammar_snapshot = copy.deepcopy(grammar)
    tokens_snapshot = list(tokens)

    initialize_cyk(grammar, tokens)

    assert grammar.to_dict() == grammar_snapshot.to_dict()
    assert tokens == tokens_snapshot


def test_result_is_deterministic_and_json_serializable():
    first = initialize_cyk(_classic_cnf(), ["b", "a", "x"])
    second = initialize_cyk(_classic_cnf(), ["b", "a", "x"])

    first_payload = json.loads(json.dumps(first.to_dict()))
    second_payload = json.loads(json.dumps(second.to_dict()))

    assert first_payload == second_payload
    assert first_payload["table"]["rows"] == [
        [["B"], ["A", "C"], []],
        [[], []],
        [[]],
    ]


@pytest.mark.parametrize(
    "tokens,exception,message",
    [
        ("baaba", TypeError, "dãy"),
        (None, TypeError, "dãy"),
        (["a", 1], TypeError, "Mỗi token"),
        (["a", ""], ValueError, "chuỗi rỗng"),
    ],
)
def test_invalid_token_inputs_are_rejected(tokens, exception, message):
    with pytest.raises(exception, match=message):
        initialize_cyk(_classic_cnf(), tokens)


@pytest.mark.parametrize(
    "start,length,exception",
    [
        (-1, 1, IndexError),
        (0, 0, IndexError),
        (2, 2, IndexError),
        (0.0, 1, TypeError),
        (0, True, TypeError),
    ],
)
def test_cell_rejects_invalid_coordinates(start, length, exception):
    table = CYKTable.empty(["a", "b", "c"])

    with pytest.raises(exception):
        table.cell(start, length)


def test_trace_lookup_returns_immutable_tuple():
    result = initialize_cyk(_classic_cnf(), ["a"])

    traces = result.traces_for(0, 1, "A")

    assert isinstance(traces, tuple)
    assert len(traces) == 1


def test_snake_case_and_sheet_alias_are_same_function():
    assert initCYK is initialize_cyk

