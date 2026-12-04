"""Kiểm thử thuật toán loại bỏ ký hiệu vô ích trong CFG (T07)."""

import json

import pytest

from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar
from app.algorithms.cnf import (
    RemoveUselessResult,
    UselessRuleChange,
    UselessStepLog,
    find_generating_variables,
    remove_non_generating,
    find_reachable_symbols,
    remove_unreachable,
    removeUseless,
    remove_useless_symbols,
    removeEpsilon,
    removeUnit,
    is_unit_production,
)


def make_grammar(
    text: str,
    start_symbol: str | None = None,
) -> Grammar:
    """Tạo Grammar từ văn phạm hợp lệ."""
    result = parseGrammar(text, start_symbol)

    assert result.success, result.errors
    assert result.grammar is not None

    return result.grammar


class TestGeneratingVariables:
    """Kiểm thử thuật toán tìm biến generating."""

    def test_single_terminal(self) -> None:
        grammar = make_grammar("S -> a")

        generating, iterations = find_generating_variables(grammar)

        assert generating == {"S"}
        assert iterations == [["S"]]

    def test_epsilon(self) -> None:
        grammar = make_grammar("S -> ε")

        generating, iterations = find_generating_variables(grammar)

        assert generating == {"S"}
        assert iterations == [["S"]]

    def test_multiple_terminals(self) -> None:
        grammar = make_grammar("S -> ab")

        generating, _ = find_generating_variables(grammar)

        assert generating == {"S"}

    def test_generating_chain(self) -> None:
        grammar = make_grammar("S -> A\nA -> B\nB -> a")

        generating, iterations = find_generating_variables(grammar)

        assert generating == {"S", "A", "B"}
        assert iterations == [["B"], ["A"], ["S"]]

    def test_multiple_variables_per_iteration(self) -> None:
        grammar = make_grammar("S -> AB\nA -> a\nB -> b")

        generating, iterations = find_generating_variables(grammar)

        assert generating == {"S", "A", "B"}
        assert iterations == [["A", "B"], ["S"]]

    def test_non_generating_self_loop(self) -> None:
        grammar = make_grammar("S -> S")

        generating, iterations = find_generating_variables(grammar)

        assert generating == set()
        assert iterations == []

    def test_non_generating_cycle(self) -> None:
        grammar = make_grammar("S -> A\nA -> B\nB -> A")

        generating, _ = find_generating_variables(grammar)

        assert generating == set()

    def test_generating_cycle(self) -> None:
        grammar = make_grammar(
            "S -> A\nA -> B\nB -> A | a"
        )

        generating, _ = find_generating_variables(grammar)

        assert generating == {"S", "A", "B"}

    def test_variable_without_productions(self) -> None:
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a"},
            productions={"S": {("a",)}},
            start_symbol="S",
        )

        generating, _ = find_generating_variables(grammar)

        assert generating == {"S"}

    def test_empty_grammar(self) -> None:
        generating, iterations = find_generating_variables(
            Grammar()
        )

        assert generating == set()
        assert iterations == []


class TestRemoveNonGenerating:
    """Kiểm thử bước loại biến non-generating."""

    def test_remove_non_generating_variable(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        result = remove_non_generating(grammar)

        assert result.variables == {"S"}
        assert result.productions == {"S": {("a",)}}

    def test_remove_rule_containing_non_generating(self) -> None:
        grammar = make_grammar(
            "S -> AB | a\nA -> b\nB -> B"
        )

        result = remove_non_generating(grammar)

        assert result.variables == {"S", "A"}
        assert result.get_productions("S") == {("a",)}
        assert "B" not in result.productions

    def test_keep_generating_but_unreachable(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")

        result = remove_non_generating(grammar)

        assert result.variables == {"S", "A"}
        assert result.productions == grammar.productions

    def test_non_generating_start(self) -> None:
        grammar = make_grammar("S -> S\nA -> a")

        result = remove_non_generating(grammar)

        assert result.variables == {"S"}
        assert result.terminals == set()
        assert result.productions == {}

    def test_preserve_epsilon(self) -> None:
        grammar = make_grammar("S -> ε")

        result = remove_non_generating(grammar)

        assert result.productions == {"S": {EPSILON}}

    def test_provided_generating_set(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        result = remove_non_generating(
            grammar,
            generating={"S"},
        )

        assert result.variables == {"S"}
        assert result.get_productions("S") == {("a",)}

    def test_no_mutation(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")
        before = grammar.to_dict()

        result = remove_non_generating(grammar)

        result.variables.add("X")
        result.productions["S"].add(("x",))

        assert grammar.to_dict() == before

    def test_invalid_input(self) -> None:
        with pytest.raises(TypeError):
            remove_non_generating(None)


class TestReachableSymbols:
    """Kiểm thử thuật toán tìm ký hiệu reachable."""

    def test_start_symbol(self) -> None:
        grammar = make_grammar("S -> a")

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S"}
        assert terminals == {"a"}

    def test_reachable_chain(self) -> None:
        grammar = make_grammar(
            "S -> A\nA -> B\nB -> a"
        )

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S", "A", "B"}
        assert terminals == {"a"}

    def test_multiple_branches(self) -> None:
        grammar = make_grammar(
            "S -> AB\nA -> a\nB -> b"
        )

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S", "A", "B"}
        assert terminals == {"a", "b"}

    def test_unreachable_variable(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S"}
        assert terminals == {"a"}

    def test_reachable_cycle(self) -> None:
        grammar = make_grammar("S -> A\nA -> S | a")

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S", "A"}
        assert terminals == {"a"}

    def test_epsilon_not_terminal(self) -> None:
        grammar = make_grammar("S -> ε")

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S"}
        assert terminals == set()

    def test_custom_start_symbol(self) -> None:
        grammar = make_grammar(
            "S -> a\nA -> b",
            start_symbol="A",
        )

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"A"}
        assert terminals == {"b"}

    def test_start_without_productions(self) -> None:
        grammar = Grammar(
            variables={"S"},
            start_symbol="S",
        )

        variables, terminals = find_reachable_symbols(grammar)

        assert variables == {"S"}
        assert terminals == set()


class TestRemoveUnreachable:
    """Kiểm thử bước loại ký hiệu unreachable."""

    def test_remove_unreachable_variable(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")

        result = remove_unreachable(grammar)

        assert result.variables == {"S"}
        assert result.productions == {"S": {("a",)}}

    def test_remove_unreachable_terminal(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")

        result = remove_unreachable(grammar)

        assert result.terminals == {"a"}

    def test_remove_unused_terminal(self) -> None:
        grammar = make_grammar("S -> a")
        grammar.terminals.add("b")

        result = remove_unreachable(grammar)

        assert result.terminals == {"a"}

    def test_keep_reachable_cycle(self) -> None:
        grammar = make_grammar("S -> A\nA -> S | a")

        result = remove_unreachable(grammar)

        assert result.to_dict() == grammar.to_dict()

    def test_remove_unreachable_cycle(self) -> None:
        grammar = make_grammar(
            "S -> a\nA -> B\nB -> A | b"
        )

        result = remove_unreachable(grammar)

        assert result.variables == {"S"}
        assert result.terminals == {"a"}

    def test_preserve_epsilon(self) -> None:
        grammar = make_grammar("S -> ε\nA -> a")

        result = remove_unreachable(grammar)

        assert result.productions == {"S": {EPSILON}}
        assert result.terminals == set()

    def test_no_mutation(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")
        before = grammar.to_dict()

        result = remove_unreachable(grammar)

        result.variables.add("X")
        result.terminals.add("x")
        result.productions["S"].add(("x",))

        assert grammar.to_dict() == before

    def test_invalid_input(self) -> None:
        with pytest.raises(TypeError):
            remove_unreachable(None)


class TestRemoveUseless:
    """Kiểm thử toàn bộ thuật toán removeUseless."""

    def test_clean_grammar(self) -> None:
        grammar = make_grammar(
            "S -> AB\nA -> a\nB -> b"
        )

        result = removeUseless(grammar)

        assert result.grammar.to_dict() == grammar.to_dict()
        assert result.log.removed_rules == []

    def test_remove_non_generating(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        result = removeUseless(grammar)

        assert result.grammar.variables == {"S"}
        assert result.log.non_generating_variables == ["A"]

    def test_remove_unreachable(self) -> None:
        grammar = make_grammar("S -> a\nA -> b")

        result = removeUseless(grammar)

        assert result.grammar.variables == {"S"}
        assert result.log.unreachable_variables == ["A"]

    def test_correct_phase_order(self) -> None:
        grammar = make_grammar(
            "S -> AB | a\nA -> b\nB -> B\nC -> c"
        )

        result = removeUseless(grammar)

        assert result.log.non_generating_variables == ["B"]
        assert result.log.unreachable_variables == ["A", "C"]
        assert result.grammar.productions == {"S": {("a",)}}

    def test_empty_language(self) -> None:
        grammar = make_grammar("S -> A\nA -> S")

        result = removeUseless(grammar)

        assert result.log.empty_language is True
        assert result.grammar.variables == {"S"}
        assert result.grammar.terminals == set()
        assert result.grammar.productions == {}

    def test_epsilon_only_language(self) -> None:
        grammar = make_grammar("S -> ε")

        result = removeUseless(grammar)

        assert result.log.empty_language is False
        assert result.grammar.productions == {"S": {EPSILON}}

    def test_epsilon_and_terminal(self) -> None:
        grammar = make_grammar("S -> ε | a\nA -> b")

        result = removeUseless(grammar)

        assert result.grammar.productions == {
            "S": {EPSILON, ("a",)}
        }
        assert result.grammar.terminals == {"a"}

    def test_non_generating_cycle(self) -> None:
        grammar = make_grammar(
            "S -> A | a\nA -> B\nB -> A"
        )

        result = removeUseless(grammar)

        assert result.grammar.variables == {"S"}
        assert result.log.non_generating_variables == ["A", "B"]

    def test_generating_cycle(self) -> None:
        grammar = make_grammar(
            "S -> A\nA -> B\nB -> A | a"
        )

        result = removeUseless(grammar)

        assert result.grammar.to_dict() == grammar.to_dict()

    def test_empty_production_set(self) -> None:
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a"},
            productions={
                "S": {("A",), ("a",)},
                "A": set(),
            },
            start_symbol="S",
        )

        result = removeUseless(grammar)

        assert result.grammar.productions == {
            "S": {("a",)}
        }

    def test_no_productions(self) -> None:
        grammar = Grammar(
            variables={"S"},
            start_symbol="S",
        )

        result = removeUseless(grammar)

        assert result.log.empty_language
        assert result.grammar.production_count() == 0

    def test_fresh_start_symbol(self) -> None:
        grammar = make_grammar("S0 -> a\nA -> b")

        result = removeUseless(grammar)

        assert result.grammar.start_symbol == "S0"
        assert result.grammar.variables == {"S0"}

    def test_custom_start_symbol(self) -> None:
        grammar = make_grammar(
            "S -> a\nA -> b",
            start_symbol="A",
        )

        result = removeUseless(grammar)

        assert result.grammar.start_symbol == "A"
        assert result.grammar.variables == {"A"}
        assert result.grammar.terminals == {"b"}

    def test_multi_character_symbols(self) -> None:
        grammar = make_grammar(
            "S0 -> A1\nA1 -> id\nB' -> num"
        )

        result = removeUseless(grammar)

        assert result.grammar.variables == {"S0", "A1"}
        assert result.grammar.terminals == {"id"}

    def test_idempotence(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        first = removeUseless(grammar).grammar
        second = removeUseless(first).grammar

        assert first.to_dict() == second.to_dict()

    def test_invalid_input_type(self) -> None:
        with pytest.raises(TypeError):
            removeUseless(None)


class TestUselessLogAndIntegration:
    """Kiểm thử log, tính độc lập và tích hợp T04."""

    def test_result_types(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        result = removeUseless(grammar)

        assert isinstance(result, RemoveUselessResult)
        assert isinstance(result.log, UselessStepLog)
        assert isinstance(
            result.log.removed_rules[0],
            UselessRuleChange,
        )

    def test_rule_count_log(self) -> None:
        grammar = make_grammar(
            "S -> AB | a\nA -> b\nB -> B\nC -> c"
        )

        result = removeUseless(grammar)

        assert result.log.rule_count_before == 5
        assert result.log.rule_count_after == 1
        assert len(result.log.removed_rules) == 4

    def test_removed_rule_phases(self) -> None:
        grammar = make_grammar(
            "S -> AB | a\nA -> b\nB -> B\nC -> c"
        )

        result = removeUseless(grammar)

        changes = {
            (change.lhs, change.rhs): change.phase
            for change in result.log.removed_rules
        }

        assert changes == {
            ("S", ("A", "B")): "non_generating",
            ("B", ("B",)): "non_generating",
            ("A", ("b",)): "unreachable",
            ("C", ("c",)): "unreachable",
        }

    def test_grammar_snapshots(self) -> None:
        grammar = make_grammar(
            "S -> AB | a\nA -> b\nB -> B\nC -> c"
        )

        result = removeUseless(grammar)

        assert result.log.grammar_before == grammar.to_dict()

        assert result.log.grammar_after_generating[
            "variables"
        ] == ["A", "C", "S"]

        assert result.log.grammar_after == (
            result.grammar.to_dict()
        )

    def test_json_serialization(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")

        data = removeUseless(grammar).to_dict()

        assert json.loads(json.dumps(data)) == data
        assert data["log"]["step"] == "remove_useless"

    def test_deterministic_result(self) -> None:
        first = make_grammar(
            "S -> AB | a\nA -> b\nB -> B\nC -> c"
        )
        second = make_grammar(
            "S -> a | AB\nC -> c\nB -> B\nA -> b"
        )

        assert removeUseless(first).to_dict() == (
            removeUseless(second).to_dict()
        )

    def test_input_grammar_not_mutated(self) -> None:
        grammar = make_grammar("S -> A | a\nA -> A")
        before = grammar.to_dict()

        result = removeUseless(grammar)

        result.grammar.variables.add("X")
        result.grammar.terminals.add("x")
        result.grammar.productions["S"].add(("x",))

        assert grammar.to_dict() == before
        assert result.grammar is not grammar

    def test_alias(self) -> None:
        grammar = make_grammar("S -> a")

        assert remove_useless_symbols(grammar).to_dict() == (
            removeUseless(grammar).to_dict()
        )

    def test_integration_with_remove_epsilon(self) -> None:
        grammar = make_grammar(
            "S -> AB\nA -> ε\nB -> b"
        )

        epsilon_result = removeEpsilon(grammar)
        result = removeUseless(epsilon_result.grammar)

        assert result.grammar.variables == {"S", "B"}
        assert result.grammar.terminals == {"b"}
        assert result.grammar.productions == {
            "S": {("B",)},
            "B": {("b",)},
        }

    def test_integration_preserves_start_epsilon(self) -> None:
        grammar = make_grammar("S -> A\nA -> ε")

        epsilon_result = removeEpsilon(grammar)
        result = removeUseless(epsilon_result.grammar)

        start = epsilon_result.grammar.start_symbol

        assert result.grammar.start_symbol == start
        assert result.grammar.variables == {start}
        assert result.grammar.productions == {
            start: {EPSILON}
        }
        assert result.log.empty_language is False


class TestFullCNFPipeline:
    """Kiểm thử tích hợp Parser, T04, T06 và T07."""

    @staticmethod
    def run_pipeline(grammar: Grammar) -> RemoveUselessResult:
        """Chạy pipeline loại epsilon, unit và useless."""
        epsilon_result = removeEpsilon(grammar)
        unit_grammar, _ = removeUnit(epsilon_result.grammar)
        return removeUseless(unit_grammar)

    def test_pipeline_removes_useless_symbols(self) -> None:
        """INT01: Kiểm tra toàn bộ pipeline."""
        grammar = make_grammar(
            "S -> AB | C\n"
            "A -> ε\n"
            "B -> b\n"
            "C -> c\n"
            "D -> D\n"
            "E -> e"
        )

        result = self.run_pipeline(grammar)

        assert result.grammar.start_symbol == "S"
        assert result.grammar.variables == {"S"}
        assert result.grammar.terminals == {"b", "c"}
        assert result.grammar.productions == {
            "S": {("b",), ("c",)}
        }

    def test_pipeline_has_no_unit_productions(self) -> None:
        """INT02: Không còn luật sinh đơn vị."""
        grammar = make_grammar(
            "S -> A\nA -> B\nB -> a"
        )

        result = self.run_pipeline(grammar)
        output = result.grammar

        assert output.productions == {"S": {("a",)}}

        assert all(
            not is_unit_production(rhs, output.variables)
            for rules in output.productions.values()
            for rhs in rules
        )

    def test_pipeline_has_no_non_generating_variables(self) -> None:
        """INT03: Không còn biến non-generating."""
        grammar = make_grammar(
            "S -> AB | a\n"
            "A -> b\n"
            "B -> B\n"
            "C -> c"
        )

        result = self.run_pipeline(grammar)
        generating, _ = find_generating_variables(
            result.grammar
        )

        assert result.grammar.variables == {"S"}
        assert generating == result.grammar.variables
        assert "B" in result.log.non_generating_variables
        assert not result.log.empty_language

    def test_pipeline_has_no_unreachable_symbols(self) -> None:
        """INT04: Không còn ký hiệu unreachable."""
        grammar = make_grammar(
            "S -> AB\n"
            "A -> a\n"
            "B -> b\n"
            "C -> c\n"
            "D -> d"
        )

        result = self.run_pipeline(grammar)
        variables, terminals = find_reachable_symbols(
            result.grammar
        )

        assert result.grammar.variables == {"S", "A", "B"}
        assert result.grammar.terminals == {"a", "b"}
        assert variables == result.grammar.variables
        assert terminals == result.grammar.terminals

    def test_pipeline_does_not_mutate_input(self) -> None:
        """INT05: Không thay đổi Grammar đầu vào."""
        grammar = make_grammar(
            "S -> AB | C\n"
            "A -> ε\n"
            "B -> b\n"
            "C -> c"
        )

        original_before = grammar.to_dict()

        epsilon_result = removeEpsilon(grammar)
        epsilon_before = epsilon_result.grammar.to_dict()

        unit_grammar, _ = removeUnit(
            epsilon_result.grammar
        )
        unit_before = unit_grammar.to_dict()

        result = removeUseless(unit_grammar)

        assert grammar.to_dict() == original_before
        assert epsilon_result.grammar.to_dict() == epsilon_before
        assert unit_grammar.to_dict() == unit_before

        assert result.grammar is not grammar
        assert result.grammar is not unit_grammar

        result.grammar.variables.add("X")
        result.grammar.terminals.add("x")
        result.grammar.add_production("X", ("x",))
        result.grammar.productions["S"].add(("x",))

        assert grammar.to_dict() == original_before
        assert epsilon_result.grammar.to_dict() == epsilon_before
        assert unit_grammar.to_dict() == unit_before

    def test_pipeline_preserves_start_epsilon(self) -> None:
        """INT06: Bảo toàn epsilon của ký hiệu bắt đầu."""
        grammar = make_grammar(
            "S -> A | a\n"
            "A -> ε\n"
            "B -> b"
        )

        epsilon_result = removeEpsilon(grammar)
        start = epsilon_result.grammar.start_symbol

        unit_grammar, _ = removeUnit(
            epsilon_result.grammar
        )

        result = removeUseless(unit_grammar)

        assert result.grammar.start_symbol == start
        assert result.grammar.variables == {start}
        assert result.grammar.terminals == {"a"}

        assert result.grammar.productions == {
            start: {EPSILON, ("a",)}
        }

        assert all(
            rhs != EPSILON or lhs == start
            for lhs, rules in result.grammar.productions.items()
            for rhs in rules
        )

        assert not result.log.empty_language

    def test_pipeline_handles_empty_language(self) -> None:
        """INT07: Xử lý ngôn ngữ rỗng."""
        grammar = make_grammar(
            "S -> A\nA -> B\nB -> A"
        )

        result = self.run_pipeline(grammar)
        start = result.grammar.start_symbol

        assert result.log.empty_language
        assert result.grammar.variables == {start}
        assert result.grammar.terminals == set()
        assert result.grammar.productions == {}

    def test_pipeline_handles_unit_cycles(self) -> None:
        """INT08: Xử lý chu trình luật sinh đơn vị."""
        grammar = make_grammar(
            "S -> A\n"
            "A -> B\n"
            "B -> A | a"
        )

        result = self.run_pipeline(grammar)

        assert result.grammar.variables == {"S"}
        assert result.grammar.terminals == {"a"}
        assert result.grammar.productions == {
            "S": {("a",)}
        }

    def test_pipeline_is_deterministic(self) -> None:
        """INT09: Kiểm tra tính nhất quán của kết quả T07."""
        first = make_grammar(
            "S -> AB | C\n"
            "A -> ε\n"
            "B -> b\n"
            "C -> c"
        )

        second = make_grammar(
            "S -> C | AB\n"
            "C -> c\n"
            "B -> b\n"
            "A -> ε"
        )

        assert self.run_pipeline(first).to_dict() == (
            self.run_pipeline(second).to_dict()
        )

    def test_pipeline_log_and_json_serialization(self) -> None:
        """INT10: Kiểm tra log và JSON sau bước T06."""
        grammar = make_grammar(
            "S -> A | a\n"
            "A -> A\n"
            "B -> b"
        )

        epsilon_result = removeEpsilon(grammar)

        unit_grammar, _ = removeUnit(
            epsilon_result.grammar
        )

        result = removeUseless(unit_grammar)
        data = result.to_dict()

        assert data["log"]["grammar_before"] == (
            unit_grammar.to_dict()
        )

        assert data["log"]["grammar_after"] == (
            result.grammar.to_dict()
        )

        assert result.log.non_generating_variables == ["A"]
        assert result.log.unreachable_variables == ["B"]

        assert result.log.rule_count_before == (
            unit_grammar.production_count()
        )

        assert result.log.rule_count_after == (
            result.grammar.production_count()
        )

        assert json.loads(json.dumps(data)) == data
