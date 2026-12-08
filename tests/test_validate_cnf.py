"""Kiểm thử CNF validator và diagnostics cho T09."""

import copy
import json

import pytest

from app.algorithms.cnf import (
    CNFRuleCheck,
    CNFViolation,
    CNFViolationCode,
    ValidateCNFResult,
    binarize,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    validate_cnf,
    validateCNF,
)
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


def _parse_valid(text, start_symbol=None):
    result = parseGrammar(text, start_symbol=start_symbol)
    assert result.success, result.errors
    assert result.grammar is not None
    return result.grammar


def _run_full_cnf_pipeline(grammar):
    g1 = removeEpsilon(grammar).grammar
    g2 = removeUnit(g1).grammar
    g3 = removeUseless(g2).grammar
    g4 = replaceTerminals(g3).grammar
    return binarize(g4).grammar


class TestValidCNF:
    """Kiểm thử các văn phạm đã đạt chuẩn CNF và trường hợp rỗng."""

    def test_standard_cnf_binary_and_terminal(self):
        grammar = _parse_valid(
            "S -> A B\n"
            "A -> a\n"
            "B -> b"
        )
        result = validateCNF(grammar)

        assert isinstance(result, ValidateCNFResult)
        assert result.is_cnf
        assert result.violations == []
        assert result.warnings == []
        assert result.summary == {
            "total_rules": 3,
            "valid_rules": 3,
            "binary_rules": 1,
            "terminal_rules": 2,
            "start_epsilon_rules": 0,
            "invalid_rules": 0,
            "violation_count": 0,
        }
        assert all(isinstance(rc, CNFRuleCheck) and rc.is_valid for rc in result.rule_checks)

    def test_start_epsilon_allowed_when_start_not_on_rhs(self):
        grammar = _parse_valid(
            "S0 -> A B | ε\n"
            "A -> a\n"
            "B -> b"
        )
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.violations == []
        assert result.summary["start_epsilon_rules"] == 1
        assert result.summary["binary_rules"] == 1
        assert result.summary["terminal_rules"] == 2

    def test_epsilon_only_language(self):
        grammar = _parse_valid("S0 -> ε")
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.summary["total_rules"] == 1
        assert result.summary["start_epsilon_rules"] == 1
        assert result.rule_checks[0].form == "S -> ε"

    def test_multichar_terminals_and_t08_variables(self):
        grammar = Grammar(
            variables={"S", "T_ID", "T_NUM", "B1"},
            terminals={"id", "num"},
            productions={
                "S": {("T_ID", "B1")},
                "B1": {("T_NUM", "T_ID")},
                "T_ID": {("id",)},
                "T_NUM": {("num",)},
            },
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.summary["binary_rules"] == 2
        assert result.summary["terminal_rules"] == 2

    def test_start_on_rhs_allowed_without_start_epsilon(self):
        # Chuẩn Hopcroft: không có S -> ε nên S được phép ở vế phải.
        grammar = _parse_valid("S -> S A | a\nA -> b")
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.violations == []

    def test_empty_grammar_valid_with_warning(self):
        result = validateCNF(Grammar())

        assert result.is_cnf
        assert result.violations == []
        assert result.rule_checks == []
        assert result.summary["total_rules"] == 0
        assert len(result.warnings) == 1

    @pytest.mark.parametrize("productions", [{}, {"S": set()}])
    def test_empty_language_grammar_valid_with_warning(self, productions):
        grammar = Grammar(
            variables={"S"},
            terminals=set(),
            productions=productions,
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.violations == []
        assert result.warnings

    def test_variable_without_productions_warns_only(self):
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a"},
            productions={"S": {("a",)}, "A": set()},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert result.is_cnf
        assert result.violations == []
        assert any("A" in w and "removeUseless" in w for w in result.warnings)


class TestCNFViolations:
    """Kiểm thử phát hiện từng loại vi phạm CNF."""

    def test_epsilon_not_start(self):
        grammar = _parse_valid("S -> A B\nA -> a | ε\nB -> b")
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert isinstance(v, CNFViolation)
        assert v.code == CNFViolationCode.EPSILON_NOT_START
        assert v.lhs == "A"
        assert v.rhs == EPSILON
        assert v.fix_step == "removeEpsilon"

    def test_start_on_rhs_with_epsilon(self):
        grammar = _parse_valid("S -> S S | a | ε")
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.START_ON_RHS_WITH_EPSILON
        assert v.lhs == "S"
        assert v.rhs == EPSILON
        assert v.fix_step == "addFreshStart"
        assert "S -> S S" in v.message

    def test_start_on_rhs_with_epsilon_many_rules_truncated(self):
        grammar = _parse_valid(
            "S -> S A | A S | S B | B S | ε\n"
            "A -> a\n"
            "B -> b"
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        v = result.violations[0]
        assert v.code == CNFViolationCode.START_ON_RHS_WITH_EPSILON
        assert "1 luật khác" in v.message

    @pytest.mark.parametrize(
        "text,expected_lhs,expected_rhs",
        [
            ("S -> A\nA -> a", "S", ("A",)),
            ("S -> S | a", "S", ("S",)),
        ],
    )
    def test_unit_production(self, text, expected_lhs, expected_rhs):
        grammar = _parse_valid(text)
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.UNIT_PRODUCTION
        assert v.lhs == expected_lhs
        assert v.rhs == expected_rhs
        assert v.fix_step == "removeUnit"

    @pytest.mark.parametrize(
        "rule_text",
        [
            "S -> a B\nB -> b",
            "S -> A b\nA -> a",
            "S -> a b",
            "S -> id num",
        ],
    )
    def test_terminal_in_binary(self, rule_text):
        grammar = _parse_valid(rule_text)
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.TERMINAL_IN_BINARY
        assert v.fix_step == "replaceTerminals"

    def test_long_rhs_variables_only(self):
        grammar = _parse_valid("S -> A B C\nA -> a\nB -> b\nC -> c")
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.LONG_RHS
        assert v.fix_step == "binarize"

    def test_long_rhs_with_terminals(self):
        grammar = _parse_valid("S -> a B c\nB -> b")
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.LONG_RHS
        assert v.fix_step == "replaceTerminals"
        assert "replaceTerminals" in v.suggestion
        assert "binarize" in v.suggestion

    def test_undeclared_symbol_in_rhs(self):
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("x", "x")}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.UNDECLARED_SYMBOL
        assert v.fix_step == "parseGrammar"
        assert v.message.count("'x'") == 1

    def test_invalid_lhs_not_in_variables(self):
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("a",)}, "X": {("a",)}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert [v.code for v in result.violations] == [CNFViolationCode.INVALID_LHS]
        assert result.summary["valid_rules"] == 1
        assert result.summary["invalid_rules"] == 1
        assert result.summary["terminal_rules"] == 1

    def test_invalid_lhs_and_long_rhs_combined(self):
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a"},
            productions={
                "S": {("a",)},
                "A": {("a",)},
                "X": {("S", "A", "S")},
            },
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert [v.code for v in result.violations] == [
            CNFViolationCode.INVALID_LHS,
            CNFViolationCode.LONG_RHS,
        ]
        bad_check = next(rc for rc in result.rule_checks if rc.lhs == "X")
        assert not bad_check.is_valid
        assert bad_check.form == "invalid"
        assert bad_check.codes == (
            CNFViolationCode.INVALID_LHS,
            CNFViolationCode.LONG_RHS,
        )
        assert result.summary["invalid_rules"] == 1
        assert result.summary["violation_count"] == 2

    def test_invalid_start_symbol_not_in_variables(self):
        grammar = Grammar(
            variables={"A"},
            terminals={"a"},
            productions={"A": {("a",)}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.INVALID_START_SYMBOL
        assert v.rhs is None
        assert v.to_dict()["rule"] is None
        assert v.fix_step == "parseGrammar"
        assert result.summary["valid_rules"] == 1
        assert result.summary["invalid_rules"] == 0
        assert result.summary["violation_count"] == 1

    def test_invalid_start_with_epsilon_rule_still_invalid(self):
        grammar = Grammar(
            variables=set(),
            terminals=set(),
            productions={"S": {EPSILON}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        codes = {v.code for v in result.violations}
        assert codes == {
            CNFViolationCode.INVALID_START_SYMBOL,
            CNFViolationCode.INVALID_LHS,
        }
        assert result.summary["start_epsilon_rules"] == 0
        assert result.summary["invalid_rules"] == 1

    def test_overlapping_symbol_sets_is_violation(self):
        grammar = Grammar(
            variables={"S", "X"},
            terminals={"X"},
            productions={"S": {("X",)}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.violations) == 1
        v = result.violations[0]
        assert v.code == CNFViolationCode.OVERLAPPING_SYMBOL_SETS
        assert v.rhs is None
        assert v.to_dict()["rule"] is None
        assert v.fix_step == "parseGrammar"
        assert "X" in v.message

    def test_undeclared_symbol_and_long_rhs_both_reported(self):
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a"},
            productions={"S": {("A", "Z", "a")}, "A": {("a",)}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert [v.code for v in result.violations] == [
            CNFViolationCode.UNDECLARED_SYMBOL,
            CNFViolationCode.LONG_RHS,
        ]
        bad_check = next(rc for rc in result.rule_checks if rc.lhs == "S")
        assert bad_check.codes == (
            CNFViolationCode.UNDECLARED_SYMBOL,
            CNFViolationCode.LONG_RHS,
        )
        assert result.summary["invalid_rules"] == 1
        assert result.summary["violation_count"] == 2

    def test_undeclared_symbol_len_1_does_not_guess_unit(self):
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("Z",)}},
            start_symbol="S",
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert [v.code for v in result.violations] == [
            CNFViolationCode.UNDECLARED_SYMBOL,
        ]

    @pytest.mark.parametrize(
        "variables,start_symbol",
        [
            (set(), ""),
            ({"S"}, "   "),
            ({"A"}, "S"),
            ({"S"}, None),
        ],
    )
    def test_empty_productions_with_invalid_start_symbol(self, variables, start_symbol):
        grammar = Grammar(
            variables=variables,
            terminals=set(),
            productions={},
            start_symbol=start_symbol,
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert [v.code for v in result.violations] == [
            CNFViolationCode.INVALID_START_SYMBOL,
        ]

    def test_skips_start_rhs_scan_when_no_start_epsilon(self, monkeypatch):
        import importlib

        mod = importlib.import_module("app.algorithms.cnf.validate_cnf")

        calls = 0
        original = mod._find_rules_with_symbol_on_rhs

        def spy(g, target):
            nonlocal calls
            calls += 1
            return original(g, target)

        monkeypatch.setattr(mod, "_find_rules_with_symbol_on_rhs", spy)

        validateCNF(_parse_valid("S -> A B\nA -> a\nB -> b"))
        assert calls == 0

        validateCNF(_parse_valid("S -> S S | a | ε"))
        assert calls == 1


class TestMultipleViolations:
    """Kiểm thử văn phạm có nhiều loại vi phạm cùng lúc."""

    def test_grammar_with_multiple_violation_types(self):
        grammar = _parse_valid(
            "S -> A | a B | A S B | ε\n"
            "A -> ε | a\n"
            "B -> b"
        )
        result = validateCNF(grammar)

        assert not result.is_cnf
        assert len(result.rule_checks) == grammar.production_count()
        found_codes = [v.code for v in result.violations]
        assert found_codes == [
            CNFViolationCode.EPSILON_NOT_START,
            CNFViolationCode.START_ON_RHS_WITH_EPSILON,
            CNFViolationCode.UNIT_PRODUCTION,
            CNFViolationCode.LONG_RHS,
            CNFViolationCode.TERMINAL_IN_BINARY,
        ]
        assert result.summary == {
            "total_rules": 7,
            "valid_rules": 2,
            "binary_rules": 0,
            "terminal_rules": 2,
            "start_epsilon_rules": 0,
            "invalid_rules": 5,
            "violation_count": 5,
        }

    def test_summary_invariant_counts(self):
        grammar = _parse_valid(
            "S0 -> A B | A | ε\n"
            "A -> a | a b\n"
            "B -> b"
        )
        result = validateCNF(grammar)
        s = result.summary

        assert s["valid_rules"] == (
            s["binary_rules"] + s["terminal_rules"] + s["start_epsilon_rules"]
        )
        assert s["valid_rules"] + s["invalid_rules"] == s["total_rules"]
        assert s["total_rules"] == grammar.production_count()
        assert s["binary_rules"] == 1
        assert s["terminal_rules"] == 2
        assert s["start_epsilon_rules"] == 1
        assert s["invalid_rules"] == 2


class TestValidateCNFContract:
    """Kiểm thử hợp đồng đầu vào, bất biến, xác định và xuất JSON."""

    @pytest.mark.parametrize("bad_input", [None, "S -> a", 123, {}, []])
    def test_invalid_input_raises_type_error(self, bad_input):
        with pytest.raises(TypeError):
            validateCNF(bad_input)

    def test_input_grammar_not_mutated(self):
        grammar = _parse_valid("S -> a S b | A | ε\nA -> b | ε")
        snapshot = copy.deepcopy(grammar)
        snapshot_dict = grammar.to_dict()

        validateCNF(grammar)

        assert grammar.variables == snapshot.variables
        assert grammar.terminals == snapshot.terminals
        assert grammar.productions == snapshot.productions
        assert grammar.start_symbol == snapshot.start_symbol
        assert grammar.to_dict() == snapshot_dict

    def test_deterministic_output(self):
        grammar = _parse_valid("S -> a B | A | A B C | ε\nA -> a | ε\nB -> b\nC -> c")
        outputs = [validateCNF(grammar).to_dict() for _ in range(3)]
        assert outputs[0] == outputs[1] == outputs[2]

    def test_json_serialization(self):
        grammar = Grammar(
            variables={"A"},
            terminals={"a"},
            productions={"A": {("a",), ("A", "a")}},
            start_symbol="S",
        )
        payload = json.loads(json.dumps(validateCNF(grammar).to_dict()))

        assert payload["step"] == "validate_cnf"
        assert payload["is_cnf"] is False
        assert payload["violations"][0]["code"] == "INVALID_START_SYMBOL"
        assert payload["violations"][0]["rhs"] is None
        assert payload["violations"][0]["rule"] is None
        assert len(payload["rule_checks"]) == 2
        assert "summary" in payload
        assert "warnings" in payload

    def test_alias_validateCNF(self):
        assert validateCNF is validate_cnf


class TestCNFPipelineValidation:
    """Kiểm thử tích hợp validateCNF với pipeline T04 -> T08."""

    @pytest.mark.parametrize(
        "text",
        [
            "S -> a S b | ε",
            "S -> A B | id\nA -> a A | ε\nB -> num | ε",
            "E -> E p T | T\nT -> T m F | F\nF -> l E r | id",
            "S -> A S A | a B\nA -> B | S\nB -> b | ε",
            "S -> a b c d",
            "S -> ε",
            "S -> A B\nA -> id\nB -> num",
        ],
    )
    def test_full_pipeline_outputs_valid_cnf(self, text):
        grammar = _parse_valid(text)
        cnf_grammar = _run_full_cnf_pipeline(grammar)

        result = validateCNF(cnf_grammar)
        assert result.is_cnf, result.violations
        assert result.violations == []

    def test_stage_by_stage_violations_disappear(self):
        g0 = _parse_valid(
            "S -> A S A | a B\n"
            "A -> B | S\n"
            "B -> b | ε"
        )
        c0 = {v.code for v in validateCNF(g0).violations}
        assert {
            CNFViolationCode.EPSILON_NOT_START,
            CNFViolationCode.UNIT_PRODUCTION,
            CNFViolationCode.TERMINAL_IN_BINARY,
            CNFViolationCode.LONG_RHS,
        }.issubset(c0)

        g1 = removeEpsilon(g0).grammar
        c1 = {v.code for v in validateCNF(g1).violations}
        assert CNFViolationCode.EPSILON_NOT_START not in c1
        assert CNFViolationCode.START_ON_RHS_WITH_EPSILON not in c1

        g2 = removeUnit(g1).grammar
        c2 = {v.code for v in validateCNF(g2).violations}
        assert CNFViolationCode.UNIT_PRODUCTION not in c2

        g3 = removeUseless(g2).grammar
        r3 = validateCNF(g3)
        assert not any("removeUseless" in w for w in r3.warnings)

        g4 = replaceTerminals(g3).grammar
        c4 = {v.code for v in validateCNF(g4).violations}
        assert CNFViolationCode.TERMINAL_IN_BINARY not in c4

        g5 = binarize(g4).grammar
        r5 = validateCNF(g5)
        assert r5.is_cnf
        assert r5.violations == []

    def test_full_pipeline_empty_language_cycle(self):
        grammar = _parse_valid("S -> A\nA -> B\nB -> A")
        cnf_grammar = _run_full_cnf_pipeline(grammar)

        result = validateCNF(cnf_grammar)
        assert result.is_cnf
        assert result.summary["total_rules"] == 0
        assert result.warnings
