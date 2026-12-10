"""Kiểm thử thuật toán CYK hoàn chỉnh (T14)."""

import copy
import json

import pytest

from app.algorithms.cnf import convert_cfg_text_to_cnf_with_trace
from app.algorithms.cyk import CYKResult, run_cyk, run_cyk_word, runCYK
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


def _ambiguous_a_grammar() -> Grammar:
    return Grammar(
        variables={"S"},
        terminals={"a"},
        productions={"S": {("S", "S"), ("a",)}},
        start_symbol="S",
    )


def test_accepts_classic_baaba_example():
    result = runCYK(_classic_cnf(), list("baaba"))

    assert isinstance(result, CYKResult)
    assert result.accepted is True
    assert result.membership == "Accepted"
    assert "S" in result.table.cell(0, 5)


@pytest.mark.parametrize("word", ["", "aab", "bbbbb", "baabb"])
def test_rejects_words_not_generated_by_classic_grammar(word):
    result = run_cyk(_classic_cnf(), list(word))

    assert result.accepted is False
    assert result.membership == "Rejected"


def test_fills_expected_cells_for_classic_example():
    result = run_cyk(_classic_cnf(), list("baaba"))

    assert result.table.cell(0, 1) == {"B"}
    assert result.table.cell(1, 1) == {"A", "C"}
    assert result.table.cell(0, 2) == {"A", "S"}
    assert result.table.cell(0, 5) == {"A", "C", "S"}


def test_binary_trace_uses_left_length_as_split():
    result = run_cyk(_ambiguous_a_grammar(), list("aaa"))

    top_traces = result.traces_for(0, 3, "S")
    assert [trace.split for trace in top_traces] == [1, 2]

    first = top_traces[0]
    assert first.start == 0
    assert first.length == 3
    assert first.rule_rhs == ("S", "S")
    assert first.left_variable == "S"
    assert first.right_variable == "S"
    assert result.table.cell(first.start, first.split) == {"S"}
    assert result.table.cell(
        first.start + first.split,
        first.length - first.split,
    ) == {"S"}


def test_split_is_relative_even_when_start_is_not_zero():
    result = run_cyk(_ambiguous_a_grammar(), list("aaaa"))

    trace = result.traces_for(1, 3, "S")[0]

    assert trace.start == 1
    assert trace.split == 1
    assert result.table.cell(1, 1) == {"S"}
    assert result.table.cell(2, 2) == {"S"}


def test_ambiguous_grammar_preserves_all_top_backpointers():
    result = run_cyk(_ambiguous_a_grammar(), list("aaaa"))

    splits = {entry.split for entry in result.traces_for(0, 4, "S")}

    assert result.accepted is True
    assert splits == {1, 2, 3}


def test_accepts_single_terminal_word():
    result = run_cyk(_classic_cnf(), ["b"])

    assert result.accepted is False
    assert result.table.cell(0, 1) == {"B"}


def test_accepts_empty_word_only_with_start_epsilon():
    grammar = Grammar(
        variables={"S"},
        terminals=set(),
        productions={"S": {EPSILON}},
        start_symbol="S",
    )

    result = run_cyk(grammar, [])

    assert result.accepted is True
    assert result.table.size == 0


def test_unknown_token_is_rejected_and_classified_outside_alphabet():
    result = run_cyk(_classic_cnf(), ["x"])

    assert result.accepted is False
    assert result.unknown_tokens == ("x",)
    assert result.tokens_not_in_grammar == ("x",)
    assert result.tokens_without_producer == ()


def test_declared_terminal_without_producer_is_classified_separately():
    grammar = Grammar(
        variables={"S"},
        terminals={"a", "x"},
        productions={"S": {("a",)}},
        start_symbol="S",
    )

    result = run_cyk(grammar, ["x"])

    assert result.unknown_tokens == ("x",)
    assert result.tokens_not_in_grammar == ()
    assert result.tokens_without_producer == ("x",)


def test_unknown_token_occurrences_are_preserved():
    result = run_cyk(_classic_cnf(), ["x", "x"])

    assert result.unknown_tokens == ("x", "x")
    assert result.tokens_not_in_grammar == ("x", "x")


def test_run_cyk_word_uses_shared_longest_terminal_tokenizer():
    grammar = Grammar(
        variables={"S", "I", "N"},
        terminals={"id", "+", "num"},
        productions={
            "S": {("I", "N")},
            "I": {("id",)},
            "N": {("num",)},
        },
        start_symbol="S",
    )

    accepted = run_cyk_word(grammar, "id num")
    rejected = run_cyk_word(grammar, "id+num")

    assert accepted.table.tokens == ("id", "num")
    assert accepted.accepted is True
    assert rejected.table.tokens == ("id", "+", "num")
    assert rejected.accepted is False


def test_non_cnf_grammar_is_rejected_with_validation_code():
    grammar = Grammar(
        variables={"S", "A"},
        terminals={"a"},
        productions={"S": {("A",)}, "A": {("a",)}},
        start_symbol="S",
    )

    with pytest.raises(ValueError, match="UNIT_PRODUCTION"):
        run_cyk(grammar, ["a"])


@pytest.mark.parametrize("bad_grammar", [None, "S -> a", 1, {}, []])
def test_wrong_grammar_type_is_rejected(bad_grammar):
    with pytest.raises(TypeError, match="Grammar"):
        run_cyk(bad_grammar, ["a"])


def test_word_wrapper_rejects_wrong_grammar_type_cleanly():
    with pytest.raises(TypeError, match="Grammar"):
        run_cyk_word(None, "a")


def test_input_grammar_and_tokens_are_not_modified():
    grammar = _classic_cnf()
    tokens = list("baaba")
    grammar_snapshot = copy.deepcopy(grammar)
    tokens_snapshot = list(tokens)

    run_cyk(grammar, tokens)

    assert grammar.to_dict() == grammar_snapshot.to_dict()
    assert tokens == tokens_snapshot


def test_long_ambiguous_word_is_accepted():
    result = run_cyk(_ambiguous_a_grammar(), list("a" * 18))

    assert result.accepted is True
    assert result.table.size == 18
    assert "S" in result.table.cell(0, 18)


def test_to_dict_is_deterministic_and_json_serializable():
    first = run_cyk(_ambiguous_a_grammar(), list("aaaa"))
    second = run_cyk(_ambiguous_a_grammar(), list("aaaa"))

    first_payload = json.loads(json.dumps(first.to_dict()))
    second_payload = json.loads(json.dumps(second.to_dict()))

    assert first_payload == second_payload
    top = next(
        item
        for item in first_payload["trace"]
        if item["start"] == 0
        and item["length"] == 4
        and item["variable"] == "S"
    )
    assert [entry["split"] for entry in top["entries"]] == [1, 2, 3]


def test_cfg_to_cnf_to_cyk_integration():
    pipeline = convert_cfg_text_to_cnf_with_trace(
        "S -> a S b | a b"
    )

    assert pipeline.success is True
    assert pipeline.output_grammar is not None
    assert run_cyk_word(pipeline.output_grammar, "aabb").accepted is True
    assert run_cyk_word(pipeline.output_grammar, "aaabbb").accepted is True
    assert run_cyk_word(pipeline.output_grammar, "abab").accepted is False


def test_snake_case_and_sheet_alias_are_same_function():
    assert runCYK is run_cyk

