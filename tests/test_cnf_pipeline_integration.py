"""Kiểm thử tích hợp toàn bộ pipeline CFG -> CNF (T15)."""

import copy
import itertools

import pytest

from app.algorithms.cnf import (
    CNFViolationCode,
    binarize,
    convert_cfg_text_to_cnf_with_trace,
    find_generating_variables,
    find_reachable_symbols,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    run_cnf_pipeline_with_trace,
    validateCNF,
)
from app.algorithms.cyk import run_cyk_word
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


CFG_TEXT = (
    "S -> a S b | A\n"
    "A -> B | ε\n"
    "B -> id"
)


def _parsed(text: str) -> Grammar:
    result = parseGrammar(text)
    assert result.success is True
    assert result.grammar is not None
    return result.grammar


def _assert_only_start_epsilon(grammar: Grammar) -> None:
    for lhs, rules in grammar.productions.items():
        if EPSILON in rules:
            assert lhs == grammar.start_symbol
            assert all(
                grammar.start_symbol not in rhs
                for productions in grammar.productions.values()
                for rhs in productions
            )


def _assert_no_unit_rules(grammar: Grammar) -> None:
    for rules in grammar.productions.values():
        for rhs in rules:
            assert not (len(rhs) == 1 and rhs[0] in grammar.variables)


def _run_steps(grammar: Grammar) -> list[Grammar]:
    after_epsilon = removeEpsilon(grammar).grammar
    after_unit = removeUnit(after_epsilon).grammar
    after_useless = removeUseless(after_unit).grammar
    after_terminals = replaceTerminals(after_useless).grammar
    after_binarize = binarize(after_terminals).grammar
    return [
        after_epsilon,
        after_unit,
        after_useless,
        after_terminals,
        after_binarize,
    ]


def test_full_pipeline_runs_all_steps_and_returns_valid_cnf():
    trace = convert_cfg_text_to_cnf_with_trace(CFG_TEXT)

    assert trace.success is True
    assert trace.is_cnf is True
    assert trace.output_grammar is not None
    assert [step.step for step in trace.steps] == [
        "remove_epsilon",
        "remove_unit",
        "remove_useless",
        "replace_terminals",
        "binarize",
        "validate_cnf",
    ]
    assert validateCNF(trace.output_grammar).is_cnf is True


def test_each_pipeline_stage_satisfies_its_contract():
    original = _parsed(CFG_TEXT)
    after_epsilon, after_unit, after_useless, after_terminals, after_binarize = (
        _run_steps(original)
    )

    _assert_only_start_epsilon(after_epsilon)
    _assert_no_unit_rules(after_unit)
    assert find_generating_variables(after_useless)[0] == after_useless.variables
    assert find_reachable_symbols(after_useless)[0] == after_useless.variables

    for rules in after_terminals.productions.values():
        for rhs in rules:
            if len(rhs) >= 2:
                assert all(symbol in after_terminals.variables for symbol in rhs)

    assert all(
        len(rhs) <= 2
        for rules in after_binarize.productions.values()
        for rhs in rules
    )
    assert validateCNF(after_binarize).is_cnf is True


def test_nullable_and_unit_cycles_are_removed_without_crashing():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a"},
        productions={
            "S": {("A",)},
            "A": {("B",), EPSILON},
            "B": {("A",), ("a",)},
        },
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert validateCNF(trace.output_grammar).is_cnf is True
    _assert_no_unit_rules(trace.output_grammar)


def test_empty_language_pipeline_is_stable_and_does_not_crash():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a"},
        productions={"S": {("A",)}, "A": {("B",)}, "B": {("B",)}},
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert trace.output_grammar.productions == {}
    assert validateCNF(trace.output_grammar).is_cnf is True


def test_duplicate_rules_do_not_duplicate_pipeline_output():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a", "b"},
        productions={"S": {("A", "B")}, "A": {("a",)}, "B": {("b",)}},
        start_symbol="S",
    )
    grammar.add_production("S", ("A", "B"))
    grammar.add_production("A", ("a",))

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert trace.output_grammar.production_count() == 3


def test_duplicate_rules_created_by_unit_removal_are_deduplicated():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a"},
        productions={
            "S": {("A",), ("B",)},
            "A": {("a",)},
            "B": {("a",)},
        },
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert trace.output_grammar.productions == {"S": {("a",)}}


def test_useless_step_removes_unreachable_terminal_and_variable():
    grammar = Grammar(
        variables={"S", "U"},
        terminals={"a", "z"},
        productions={"S": {("a",)}, "U": {("z",)}},
        start_symbol="S",
    )

    after_useless = removeUseless(grammar).grammar
    reachable_variables, reachable_terminals = find_reachable_symbols(after_useless)

    assert reachable_variables == after_useless.variables == {"S"}
    assert reachable_terminals == after_useless.terminals == {"a"}
    assert "U" not in after_useless.productions


def test_fresh_start_avoids_existing_s0_name_collision():
    grammar = _parsed("S -> a S | ε\nS0 -> b")

    after_epsilon = removeEpsilon(grammar)

    assert after_epsilon.log.fresh_start_created is True
    assert after_epsilon.grammar.start_symbol == "S1"
    assert "S0" in after_epsilon.grammar.variables


def test_intermediate_variable_names_avoid_existing_collisions():
    grammar = Grammar(
        variables={"S", "A", "B", "C", "T_A", "T_A_1", "B1", "B2"},
        terminals={"a", "b", "c"},
        productions={
            "S": {
                ("a", "A", "B", "C"),
                ("T_A", "T_A_1"),
                ("B1", "B2"),
            },
            "A": {("a",)},
            "B": {("b",)},
            "C": {("c",)},
            "T_A": {("b",)},
            "T_A_1": {("c",)},
            "B1": {("b",)},
            "B2": {("b",)},
        },
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert "T_A_2" in trace.output_grammar.variables
    assert "B3" in trace.output_grammar.variables
    assert len(trace.output_grammar.variables) == len(set(trace.output_grammar.variables))
    assert validateCNF(trace.output_grammar).is_cnf is True


def test_validator_reports_multiple_error_codes_together():
    grammar = Grammar(
        variables={"S", "A", "B", "C", "a"},
        terminals={"a", "b"},
        productions={
            "S": {("A",), ("b", "B"), ("A", "B", "C")},
            "A": {EPSILON, ("b",)},
        },
        start_symbol="S",
    )

    result = validateCNF(grammar)
    codes = {violation.code for violation in result.violations}

    assert result.is_cnf is False
    assert CNFViolationCode.UNIT_PRODUCTION in codes
    assert CNFViolationCode.TERMINAL_IN_BINARY in codes
    assert CNFViolationCode.LONG_RHS in codes
    assert CNFViolationCode.EPSILON_NOT_START in codes
    assert CNFViolationCode.OVERLAPPING_SYMBOL_SETS in codes


@pytest.mark.parametrize(
    "runner,grammar",
    [
        (
            lambda g: removeEpsilon(g).grammar,
            Grammar(
                variables={"S", "A"},
                terminals={"a"},
                productions={"S": {("A",)}, "A": {EPSILON, ("a",)}},
                start_symbol="S",
            ),
        ),
        (
            lambda g: removeUnit(g).grammar,
            Grammar(
                variables={"S", "A"},
                terminals={"a"},
                productions={"S": {("A",)}, "A": {("a",)}},
                start_symbol="S",
            ),
        ),
        (
            lambda g: removeUseless(g).grammar,
            Grammar(
                variables={"S", "A"},
                terminals={"a"},
                productions={"S": {("a",)}, "A": {("a",)}},
                start_symbol="S",
            ),
        ),
        (
            lambda g: replaceTerminals(g).grammar,
            Grammar(
                variables={"S", "A"},
                terminals={"a"},
                productions={"S": {("a", "A")}, "A": {("a",)}},
                start_symbol="S",
            ),
        ),
        (
            lambda g: binarize(g).grammar,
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
        ),
    ],
)
def test_each_transformation_preserves_input_grammar(runner, grammar):
    snapshot = copy.deepcopy(grammar)

    output = runner(grammar)

    assert grammar.to_dict() == snapshot.to_dict()
    assert output is not grammar


def test_full_pipeline_preserves_input_grammar():
    grammar = _parsed(CFG_TEXT)
    snapshot = copy.deepcopy(grammar)

    run_cnf_pipeline_with_trace(grammar)

    assert grammar.to_dict() == snapshot.to_dict()


def test_second_pipeline_run_remains_valid_and_error_free():
    first = convert_cfg_text_to_cnf_with_trace(CFG_TEXT)
    assert first.output_grammar is not None

    second = run_cnf_pipeline_with_trace(first.output_grammar)

    assert first.success is True
    assert second.success is True
    assert second.errors == []
    assert second.output_grammar is not None
    assert validateCNF(second.output_grammar).is_cnf is True


def test_second_pipeline_run_preserves_membership_on_sample_words():
    first = convert_cfg_text_to_cnf_with_trace(CFG_TEXT)
    assert first.output_grammar is not None
    second = run_cnf_pipeline_with_trace(first.output_grammar)
    assert second.output_grammar is not None

    alphabet_words = [
        "",
        "id",
        "a id b",
        "a a id b b",
        "a b",
        "id id",
        "b",
    ]

    expected = [True, True, True, True, True, False, False]
    first_membership = [
        run_cyk_word(first.output_grammar, word).accepted
        for word in alphabet_words
    ]
    second_membership = [
        run_cyk_word(second.output_grammar, word).accepted
        for word in alphabet_words
    ]

    assert first_membership == expected
    assert second_membership == expected


def test_already_cnf_grammar_remains_valid_after_pipeline():
    grammar = Grammar(
        variables={"S", "A", "B"},
        terminals={"a", "b"},
        productions={"S": {("A", "B")}, "A": {("a",)}, "B": {("b",)}},
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is True
    assert trace.output_grammar is not None
    assert trace.output_grammar.to_dict() == grammar.to_dict()


def test_pipeline_reports_overlapping_symbol_sets_without_crashing():
    grammar = Grammar(
        variables={"S", "a"},
        terminals={"a"},
        productions={"S": {("a",)}},
        start_symbol="S",
    )

    trace = run_cnf_pipeline_with_trace(grammar)

    assert trace.success is False
    assert any(error["code"] == "OVERLAPPING_SYMBOL_SETS" for error in trace.errors)


def test_pipeline_report_is_deterministic_for_same_input():
    first = convert_cfg_text_to_cnf_with_trace(CFG_TEXT)
    second = convert_cfg_text_to_cnf_with_trace(CFG_TEXT)

    assert first.to_dict() == second.to_dict()


@pytest.mark.parametrize("length", range(7))
def test_idempotent_outputs_agree_for_all_short_ab_words(length):
    first = convert_cfg_text_to_cnf_with_trace("S -> a S b | a b")
    assert first.output_grammar is not None
    second = run_cnf_pipeline_with_trace(first.output_grammar)
    assert second.output_grammar is not None

    for letters in itertools.product("ab", repeat=length):
        word = "".join(letters)
        assert run_cyk_word(first.output_grammar, word).accepted == run_cyk_word(
            second.output_grammar,
            word,
        ).accepted

