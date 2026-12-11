"""Kiểm thử module log/diagnostics từng bước CFG -> CNF và bất biến input (T12)."""

import copy
import json

import pytest

from app.algorithms.cnf import (
    CNFPipelineTrace,
    CNFStepDiagnostic,
    DiagnosticRuleChange,
    addFreshStart,
    binarize,
    convert_cfg_text_to_cnf_with_trace,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    run_cnf_pipeline_with_trace,
    trace_binarize,
    trace_remove_epsilon,
    trace_remove_unit,
    trace_remove_useless,
    trace_replace_terminals,
    trace_validate_cnf,
    traceCNFPipeline,
    validateCNF,
)
from app.algorithms.cyk import buildCNFIndex
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


def _parse_valid(text, start_symbol=None):
    result = parseGrammar(text, start_symbol=start_symbol)
    assert result.success and result.grammar is not None, result.errors
    return result.grammar


def _snapshot(grammar):
    return copy.deepcopy(grammar), copy.deepcopy(grammar.to_dict())


def _assert_grammar_unchanged(grammar, snap_obj, snap_dict):
    assert grammar.variables == snap_obj.variables
    assert grammar.terminals == snap_obj.terminals
    assert grammar.productions == snap_obj.productions
    assert grammar.start_symbol == snap_obj.start_symbol
    assert grammar.to_dict() == snap_dict


class TestInputImmutabilitySnapshots:
    """Chụp snapshot/deepcopy trước và sau từng hàm để chứng minh input không đổi."""

    @pytest.mark.parametrize(
        "name,fn",
        [
            ("addFreshStart", addFreshStart),
            ("removeEpsilon", removeEpsilon),
            ("removeUnit", removeUnit),
            ("removeUseless", removeUseless),
            ("replaceTerminals", replaceTerminals),
            ("binarize", binarize),
            ("validateCNF", validateCNF),
        ],
    )
    def test_core_cnf_functions_do_not_mutate_input(self, name, fn):
        grammar = _parse_valid(
            "S -> a A b | B | ε\n"
            "A -> a A | a\n"
            "B -> C\n"
            "C -> c\n"
            "U -> u"
        )
        snap_obj, snap_dict = _snapshot(grammar)

        output = fn(grammar)

        _assert_grammar_unchanged(grammar, snap_obj, snap_dict)
        if hasattr(output, "grammar"):
            assert output.grammar is not grammar

    def test_build_cnf_index_does_not_mutate_input(self):
        cnf = _parse_valid("S -> A B\nA -> a\nB -> b")
        snap_obj, snap_dict = _snapshot(cnf)

        buildCNFIndex(cnf)

        _assert_grammar_unchanged(cnf, snap_obj, snap_dict)

    @pytest.mark.parametrize(
        "name,fn",
        [
            ("trace_remove_epsilon", trace_remove_epsilon),
            ("trace_remove_unit", trace_remove_unit),
            ("trace_remove_useless", trace_remove_useless),
            ("trace_replace_terminals", trace_replace_terminals),
            ("trace_binarize", trace_binarize),
            ("trace_validate_cnf", trace_validate_cnf),
        ],
    )
    def test_trace_wrappers_do_not_mutate_input(self, name, fn):
        grammar = _parse_valid(
            "S -> a A b | B | ε\n"
            "A -> a A | a\n"
            "B -> C\n"
            "C -> c\n"
            "D -> D a"
        )
        snap_obj, snap_dict = _snapshot(grammar)

        out, diag = fn(grammar)

        _assert_grammar_unchanged(grammar, snap_obj, snap_dict)
        assert isinstance(diag, CNFStepDiagnostic)
        assert diag.input_grammar == snap_dict
        if isinstance(out, Grammar):
            assert out is not grammar

    def test_full_pipeline_trace_does_not_mutate_input(self):
        grammar = _parse_valid(
            "S -> A S A | a B\n"
            "A -> B | S\n"
            "B -> b | ε"
        )
        snap_obj, snap_dict = _snapshot(grammar)

        trace = run_cnf_pipeline_with_trace(grammar)

        _assert_grammar_unchanged(grammar, snap_obj, snap_dict)
        assert trace.output_grammar is not grammar
        assert trace.input_grammar == snap_dict

    def test_mutating_output_does_not_affect_input_or_logged_snapshots(self):
        grammar = _parse_valid("S -> a S b | ε")
        snap_obj, snap_dict = _snapshot(grammar)

        trace = run_cnf_pipeline_with_trace(grammar)
        assert trace.output_grammar is not None

        logged_final_before = copy.deepcopy(trace.steps[-1].output_grammar)
        trace_dict_before = copy.deepcopy(trace.to_dict())

        # Sửa trực tiếp Grammar đầu ra sau khi chạy pipeline.
        trace.output_grammar.add_production("Z", ("z",))
        trace.output_grammar.terminals.add("z")

        _assert_grammar_unchanged(grammar, snap_obj, snap_dict)
        assert trace.steps[-1].output_grammar == logged_final_before
        assert trace.input_grammar == snap_dict
        assert trace_dict_before["output_grammar"] != trace.output_grammar.to_dict()


class TestStepDiagnostics:
    """Kiểm thử cấu trúc log chi tiết cho từng bước biến đổi riêng lẻ."""

    def test_trace_remove_epsilon_logs_changes_and_reasons(self):
        grammar = _parse_valid("S -> a S b | ε")
        out, diag = trace_remove_epsilon(grammar)

        assert diag.step == "remove_epsilon"
        assert diag.status == "changed"
        assert diag.changed
        assert diag.rule_count_before == 2
        assert diag.rule_count_after == out.production_count()
        assert diag.rule_delta == diag.rule_count_after - diag.rule_count_before
        assert diag.details["fresh_start_created"] is True
        assert diag.details["preserves_epsilon"] is True
        assert all(isinstance(c, DiagnosticRuleChange) and c.reason for c in diag.added_rules)
        assert all(isinstance(c, DiagnosticRuleChange) and c.reason for c in diag.removed_rules)
        assert any(c.lhs == "S" and c.rhs == EPSILON for c in diag.removed_rules)

    def test_trace_remove_unit_logs_closures_cycles_and_reasons(self):
        grammar = _parse_valid(
            "S -> A\n"
            "A -> B | a\n"
            "B -> A | b"
        )
        out, diag = trace_remove_unit(grammar)

        assert diag.step == "remove_unit"
        assert diag.status == "changed"
        assert diag.changed
        assert len(diag.removed_rules) == 3
        assert len(diag.added_rules) >= 2
        assert all(c.action == "removed" and c.reason for c in diag.removed_rules)
        assert all(c.action == "added" and c.reason for c in diag.added_rules)
        assert diag.details["cycles"]
        assert "S" in diag.details["unit_closures"]
        assert diag.output_grammar == out.to_dict()

    def test_trace_remove_unit_warns_when_variable_loses_all_rules(self):
        grammar = _parse_valid(
            "S -> a\n"
            "A -> B\n"
            "B -> A"
        )
        _, diag = trace_remove_unit(grammar)

        assert diag.changed
        assert any("A" in w and "B" in w for w in diag.warnings)

    def test_trace_remove_useless_logs_phases_and_warnings(self):
        grammar = _parse_valid(
            "S -> a | A\n"
            "A -> A a\n"
            "U -> u"
        )
        out, diag = trace_remove_useless(grammar)

        assert diag.step == "remove_useless"
        assert diag.status == "changed"
        assert diag.changed
        assert diag.added_rules == []
        assert len(diag.removed_rules) == 3
        assert any("[non_generating]" in c.reason for c in diag.removed_rules)
        assert any("[unreachable]" in c.reason for c in diag.removed_rules)
        assert "A" in diag.details["non_generating_variables"]
        assert "U" in diag.details["unreachable_variables"]
        assert diag.output_grammar == out.to_dict()

    def test_trace_replace_terminals_logs_terminal_map_and_changes(self):
        grammar = _parse_valid("S -> a A b\nA -> a")
        out, diag = trace_replace_terminals(grammar)

        assert diag.step == "replace_terminals"
        assert diag.status == "changed"
        assert diag.changed
        assert diag.details["terminal_map"] == {"a": "T_A", "b": "T_B"}
        assert len(diag.removed_rules) == 1
        assert len(diag.added_rules) == 3
        assert all(c.reason for c in diag.added_rules + diag.removed_rules)
        assert diag.output_grammar == out.to_dict()

    def test_trace_binarize_logs_binary_split_and_new_variables(self):
        grammar = _parse_valid("S -> A B C D\nA -> a\nB -> b\nC -> c\nD -> d")
        out, diag = trace_binarize(grammar)

        assert diag.step == "binarize"
        assert diag.status == "changed"
        assert diag.changed
        assert len(diag.details["new_variables"]) == 2
        assert len(diag.removed_rules) == 1
        assert len(diag.added_rules) == 3
        assert diag.rule_delta == 2
        assert diag.output_grammar == out.to_dict()

    def test_trace_validate_cnf_passed_and_failed(self):
        valid_g = _parse_valid("S -> A B\nA -> a\nB -> b")
        val_ok, diag_ok = trace_validate_cnf(valid_g)

        assert val_ok.is_cnf
        assert diag_ok.step == "validate_cnf"
        assert diag_ok.status == "passed"
        assert not diag_ok.changed
        assert diag_ok.violations == []
        assert diag_ok.input_grammar == diag_ok.output_grammar

        bad_g = _parse_valid("S -> a B | A\nA -> a\nB -> b")
        val_bad, diag_bad = trace_validate_cnf(bad_g)

        assert not val_bad.is_cnf
        assert diag_bad.status == "failed"
        assert len(diag_bad.violations) == 2
        assert diag_bad.rule_delta == 0


class TestUnchangedSteps:
    """Kiểm thử log cho các bước không làm thay đổi văn phạm."""

    def test_already_cnf_grammar_marks_all_transform_steps_unchanged(self):
        grammar = _parse_valid("S -> A B\nA -> a\nB -> b")
        trace = run_cnf_pipeline_with_trace(grammar)

        assert trace.success
        assert trace.is_cnf
        assert len(trace.steps) == 6
        assert trace.total_added_rules == 0
        assert trace.total_removed_rules == 0
        assert trace.total_rules_before == 3
        assert trace.total_rules_after == 3

        for step in trace.steps[:5]:
            assert step.status == "unchanged"
            assert not step.changed
            assert step.rule_delta == 0
            assert step.added_rules == []
            assert step.removed_rules == []
            assert step.input_grammar == step.output_grammar

        assert trace.steps[5].step == "validate_cnf"
        assert trace.steps[5].status == "passed"

    @pytest.mark.parametrize(
        "runner",
        [
            trace_remove_epsilon,
            trace_remove_unit,
            trace_remove_useless,
            trace_replace_terminals,
            trace_binarize,
        ],
    )
    def test_single_step_unchanged_contract(self, runner):
        grammar = _parse_valid("S -> A B\nA -> a\nB -> b")
        out, diag = runner(grammar)

        assert diag.status == "unchanged"
        assert not diag.changed
        assert diag.rule_delta == 0
        assert out.to_dict() == grammar.to_dict()


class TestErrorAndEdgeCaseDiagnostics:
    """Kiểm thử log khi grammar lỗi cú pháp, lỗi cấu trúc hoặc rơi vào biên."""

    def test_invalid_cfg_text_returns_parse_errors_in_trace(self):
        trace = convert_cfg_text_to_cnf_with_trace("S -> A B\nA b\nb -> c")

        assert isinstance(trace, CNFPipelineTrace)
        assert not trace.success
        assert not trace.is_cnf
        assert trace.input_grammar is None
        assert trace.output_grammar is None
        assert trace.steps == []
        assert trace.validation is None
        assert len(trace.errors) >= 2
        assert all(err["stage"] == "parse_grammar" for err in trace.errors)
        assert trace.total_rules_before == 0
        assert trace.total_rules_after == 0

    def test_empty_cfg_text_returns_empty_input_error(self):
        trace = convert_cfg_text_to_cnf_with_trace("   \n\t ")

        assert not trace.success
        assert not trace.is_cnf
        assert trace.errors[0]["code"] == "EMPTY_INPUT"
        assert trace.errors[0]["stage"] == "parse_grammar"

    @pytest.mark.parametrize("bad_input", [None, 123, "S -> a", {}])
    def test_invalid_grammar_type_raises_type_error(self, bad_input):
        with pytest.raises(TypeError):
            run_cnf_pipeline_with_trace(bad_input)
        with pytest.raises(TypeError):
            trace_remove_epsilon(bad_input)
        with pytest.raises(TypeError):
            trace_validate_cnf(bad_input)

    def test_overlapping_symbol_sets_fails_validation_in_pipeline(self):
        overlapping = Grammar(
            variables={"S", "X"},
            terminals={"X"},
            productions={"S": {("X",)}},
            start_symbol="S",
        )
        trace = run_cnf_pipeline_with_trace(overlapping)

        assert not trace.success
        assert not trace.is_cnf
        assert trace.steps[-1].step == "validate_cnf"
        assert trace.steps[-1].status == "failed"
        assert any(e["code"] == "OVERLAPPING_SYMBOL_SETS" for e in trace.errors)
        assert trace.output_grammar is not overlapping

    def test_invalid_start_symbol_fails_early_in_pipeline(self):
        bad_start = Grammar(
            variables={"A"},
            terminals={"a"},
            productions={"A": {("a",)}},
            start_symbol="S",
        )
        trace = run_cnf_pipeline_with_trace(bad_start)

        assert not trace.success
        assert not trace.is_cnf
        assert trace.steps[-1].step == "validate_cnf"
        assert trace.steps[-1].status == "failed"
        assert any(e["code"] == "INVALID_START_SYMBOL" for e in trace.errors)

    def test_step_value_error_captured_gracefully(self, monkeypatch):
        import importlib

        mod = importlib.import_module("app.algorithms.cnf.diagnostics")

        def fail_replace(_grammar):
            raise ValueError("Ký hiệu 'z' chưa được khai báo.")

        monkeypatch.setattr(mod, "replaceTerminals", fail_replace)

        grammar = _parse_valid("S -> a b")
        trace = run_cnf_pipeline_with_trace(grammar)

        assert not trace.success
        assert not trace.is_cnf
        failed_step = next(s for s in trace.steps if s.step == "replace_terminals")
        assert failed_step.status == "failed"
        assert any(e["code"] == "STEP_EXECUTION_ERROR" for e in trace.errors)
        assert trace.steps[-1].step == "validate_cnf"

    def test_empty_language_cycle_records_warnings_and_stays_valid_cnf(self):
        trace = convert_cfg_text_to_cnf_with_trace("S -> A\nA -> B\nB -> A")

        assert trace.success
        assert trace.is_cnf
        assert trace.total_rules_after == 0
        assert any("[remove_useless]" in w for w in trace.warnings)
        assert any("[validate_cnf]" in w for w in trace.warnings)

    def test_epsilon_only_language_preserves_start_epsilon_with_warnings(self):
        # Theo Hopcroft, S -> ε (S không ở vế phải) đã hợp lệ CNF, không tạo S0.
        direct = convert_cfg_text_to_cnf_with_trace("S -> ε")
        assert direct.success
        assert direct.is_cnf
        assert direct.output_grammar is not None
        assert direct.output_grammar.start_symbol == "S"
        assert direct.output_grammar.productions == {"S": {EPSILON}}

        # Khi S nullable gián tiếp qua A -> ε, biến A mất hết luật sẽ sinh warning.
        indirect = convert_cfg_text_to_cnf_with_trace("S -> A\nA -> ε")
        assert indirect.success
        assert indirect.is_cnf
        assert indirect.output_grammar is not None
        assert indirect.output_grammar.start_symbol == "S"
        assert indirect.output_grammar.productions == {"S": {EPSILON}}
        assert any("[remove_epsilon]" in w for w in indirect.warnings)


class TestFullPipelineTraceAndContract:
    """Kiểm thử toàn pipeline, tính liên kết giữa các bước, determinism và JSON."""

    @pytest.mark.parametrize(
        "text",
        [
            "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num",
            "S -> ( S ) | S S | ε",
            "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c",
            "S -> A S A | a B\nA -> B | S\nB -> b | ε",
        ],
    )
    def test_full_pipeline_step_chaining_and_cyk_index_ready(self, text):
        trace = convert_cfg_text_to_cnf_with_trace(text)

        assert trace.success
        assert trace.is_cnf
        assert trace.errors == []
        assert trace.output_grammar is not None
        assert [s.step for s in trace.steps] == [
            "remove_epsilon",
            "remove_unit",
            "remove_useless",
            "replace_terminals",
            "binarize",
            "validate_cnf",
        ]

        # Output của bước trước phải khớp chính xác input của bước kế tiếp.
        for idx in range(len(trace.steps) - 1):
            assert trace.steps[idx].output_grammar == trace.steps[idx + 1].input_grammar

        # Tiêu đề không chứa mã task nội bộ.
        for step in trace.steps:
            for code in ("T04", "T06", "T07", "T08", "T09", "T12"):
                assert code not in step.title

        # Kết quả cuối nối thẳng sang buildCNFIndex (T11) thành công.
        index = buildCNFIndex(trace.output_grammar)
        assert index.terminal_index

    def test_deterministic_and_json_serializable(self):
        text = "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c"
        outputs = [
            convert_cfg_text_to_cnf_with_trace(text).to_dict()
            for _ in range(3)
        ]

        assert outputs[0] == outputs[1] == outputs[2]

        dumped = json.dumps(outputs[0], ensure_ascii=False)
        reloaded = json.loads(dumped)
        assert reloaded["success"] is True
        assert reloaded["is_cnf"] is True
        assert len(reloaded["steps"]) == 6

    def test_alias_traceCNFPipeline(self):
        assert traceCNFPipeline is run_cnf_pipeline_with_trace
