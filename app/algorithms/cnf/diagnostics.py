"""Module log và chẩn đoán từng bước cho pipeline chuyển đổi CFG sang CNF (T12)."""

import copy
from dataclasses import dataclass, field
from typing import Any

from app.algorithms.cnf.binarize import binarize, replaceTerminals
from app.algorithms.cnf.remove_epsilon import removeEpsilon
from app.algorithms.cnf.remove_unit import removeUnit
from app.algorithms.cnf.remove_useless import removeUseless
from app.algorithms.cnf.validate_cnf import ValidateCNFResult, validateCNF
from app.models.grammar import EPSILON, Grammar, Production
from app.services.parser import parseGrammar


def _format_rhs(rhs: Production) -> str:
    if rhs == EPSILON:
        return "ε"
    return " ".join(rhs)


def _format_rule(lhs: str, rhs: Production) -> str:
    return f"{lhs} -> {_format_rhs(rhs)}"


def _validate_grammar_input(grammar: object) -> None:
    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là một đối tượng Grammar hợp lệ.")


def _sort_changes(changes: list["DiagnosticRuleChange"]) -> list["DiagnosticRuleChange"]:
    return sorted(changes, key=lambda c: (c.lhs, c.rhs, c.action, c.reason))


@dataclass(frozen=True)
class DiagnosticRuleChange:
    """Thông tin chuẩn hóa của một luật sinh được thêm hoặc xóa kèm nguyên nhân."""

    action: str
    lhs: str
    rhs: Production
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "action": self.action,
            "lhs": self.lhs,
            "rhs": list(self.rhs),
            "rule": _format_rule(self.lhs, self.rhs),
            "reason": self.reason,
        }


@dataclass
class CNFStepDiagnostic:
    """Cấu trúc log và chẩn đoán thống nhất cho từng bước trong pipeline CFG -> CNF."""

    step: str
    title: str
    status: str
    changed: bool
    input_grammar: dict[str, Any]
    output_grammar: dict[str, Any]
    rule_count_before: int
    rule_count_after: int
    added_rules: list[DiagnosticRuleChange] = field(default_factory=list)
    removed_rules: list[DiagnosticRuleChange] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    violations: list[dict[str, Any]] = field(default_factory=list)
    summary: str = ""
    details: dict[str, Any] = field(default_factory=dict)

    @property
    def rule_delta(self) -> int:
        return self.rule_count_after - self.rule_count_before

    def to_dict(self) -> dict[str, Any]:
        return {
            "step": self.step,
            "title": self.title,
            "status": self.status,
            "changed": self.changed,
            "input_grammar": copy.deepcopy(self.input_grammar),
            "output_grammar": copy.deepcopy(self.output_grammar),
            "rule_count_before": self.rule_count_before,
            "rule_count_after": self.rule_count_after,
            "rule_delta": self.rule_delta,
            "added_rules": [c.to_dict() for c in self.added_rules],
            "removed_rules": [c.to_dict() for c in self.removed_rules],
            "warnings": list(self.warnings),
            "violations": copy.deepcopy(self.violations),
            "summary": self.summary,
            "details": copy.deepcopy(self.details),
        }


@dataclass
class CNFPipelineTrace:
    """Kết quả tổng hợp toàn bộ pipeline chuyển đổi CFG sang CNF kèm trace chi tiết."""

    success: bool
    is_cnf: bool
    input_grammar: dict[str, Any] | None = None
    output_grammar: Grammar | None = None
    steps: list[CNFStepDiagnostic] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[dict[str, Any]] = field(default_factory=list)
    validation: ValidateCNFResult | None = None

    @property
    def total_rules_before(self) -> int:
        if self.steps:
            return self.steps[0].rule_count_before
        if self.input_grammar is None:
            return 0
        prods = self.input_grammar.get("productions", {})
        return sum(len(rules) for rules in prods.values())

    @property
    def total_rules_after(self) -> int:
        if self.output_grammar is None:
            return 0
        return self.output_grammar.production_count()

    @property
    def total_added_rules(self) -> int:
        return sum(len(step.added_rules) for step in self.steps)

    @property
    def total_removed_rules(self) -> int:
        return sum(len(step.removed_rules) for step in self.steps)

    def to_dict(self) -> dict[str, Any]:
        return {
            "success": self.success,
            "is_cnf": self.is_cnf,
            "input_grammar": (
                copy.deepcopy(self.input_grammar)
                if self.input_grammar is not None
                else None
            ),
            "output_grammar": (
                self.output_grammar.to_dict()
                if self.output_grammar is not None
                else None
            ),
            "total_rules_before": self.total_rules_before,
            "total_rules_after": self.total_rules_after,
            "total_added_rules": self.total_added_rules,
            "total_removed_rules": self.total_removed_rules,
            "steps": [step.to_dict() for step in self.steps],
            "warnings": list(self.warnings),
            "errors": copy.deepcopy(self.errors),
            "validation": (
                self.validation.to_dict()
                if self.validation is not None
                else None
            ),
        }


def trace_remove_epsilon(grammar: Grammar) -> tuple[Grammar, CNFStepDiagnostic]:
    """Chạy bước loại bỏ ε-production và trả về văn phạm mới kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    before_snapshot = grammar.to_dict()
    before_count = grammar.production_count()

    result = removeEpsilon(grammar)
    log = result.log

    added = _sort_changes(
        [
            DiagnosticRuleChange(
                action="added",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.added_rules
        ]
    )
    removed = _sort_changes(
        [
            DiagnosticRuleChange(
                action="removed",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.removed_rules
        ]
    )

    changed = bool(added or removed or log.fresh_start_created)
    if changed:
        summary = (
            f"Loại bỏ {len(removed)} luật ε, thêm {len(added)} luật thay thế "
            f"(số luật: {before_count} -> {log.rule_count_after})."
        )
    elif log.preserves_epsilon:
        summary = (
            f"Không có luật ε vi phạm CNF cần loại bỏ; "
            f"giữ nguyên luật {log.new_start_symbol} -> ε."
        )
    else:
        summary = "Không có luật ε cần loại bỏ; văn phạm được giữ nguyên."

    diagnostic = CNFStepDiagnostic(
        step="remove_epsilon",
        title="Loại bỏ luật sinh rỗng (ε-production)",
        status="changed" if changed else "unchanged",
        changed=changed,
        input_grammar=before_snapshot,
        output_grammar=result.grammar.to_dict(),
        rule_count_before=before_count,
        rule_count_after=log.rule_count_after,
        added_rules=added,
        removed_rules=removed,
        warnings=list(log.warnings),
        summary=summary,
        details={
            "nullable_variables": list(log.nullable_variables),
            "nullable_iterations": [list(it) for it in log.nullable_iterations],
            "fresh_start_created": log.fresh_start_created,
            "old_start_symbol": log.old_start_symbol,
            "new_start_symbol": log.new_start_symbol,
            "fresh_start_reason": log.fresh_start_reason,
            "preserves_epsilon": log.preserves_epsilon,
        },
    )
    return result.grammar, diagnostic


def trace_remove_unit(grammar: Grammar) -> tuple[Grammar, CNFStepDiagnostic]:
    """Chạy bước loại bỏ luật đơn vị và trả về văn phạm mới kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    before_snapshot = grammar.to_dict()
    before_count = grammar.production_count()

    result = removeUnit(grammar)
    log = result.log

    removed = _sort_changes(
        [
            DiagnosticRuleChange(
                action="removed",
                lhs=rule["lhs"],
                rhs=(rule["rhs"],),
                reason=(
                    f"Loại bỏ luật đơn vị {rule['lhs']} -> {rule['rhs']} "
                    "sau khi thay bằng các luật không đơn vị từ unit-closure."
                ),
            )
            for rule in log.original_unit_rules
        ]
    )

    added_list: list[DiagnosticRuleChange] = []
    for lhs, rhs_list in sorted(log.added_productions.items()):
        closure = ", ".join(log.unit_closures.get(lhs, [lhs]))
        for rhs_items in rhs_list:
            rhs_tuple: Production = tuple(rhs_items)
            added_list.append(
                DiagnosticRuleChange(
                    action="added",
                    lhs=lhs,
                    rhs=rhs_tuple,
                    reason=f"Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT({lhs}) = {{{closure}}}.",
                )
            )
    added = _sort_changes(added_list)

    warnings: list[str] = []
    newly_empty = [
        var
        for var in sorted(grammar.variables)
        if grammar.get_productions(var) and not result.grammar.get_productions(var)
    ]
    if newly_empty:
        warnings.append(
            f"Các biến không còn luật sinh sau bước loại luật đơn vị: {', '.join(newly_empty)} "
            "(sẽ được dọn ở bước loại ký hiệu vô ích)."
        )

    changed = bool(removed or added)
    if changed:
        summary = (
            f"Loại bỏ {len(removed)} luật đơn vị, bổ sung {len(added)} luật kế thừa "
            f"(số luật: {before_count} -> {log.final_production_count})."
        )
    else:
        summary = "Không có luật đơn vị A -> B cần loại bỏ; văn phạm được giữ nguyên."

    diagnostic = CNFStepDiagnostic(
        step="remove_unit",
        title="Loại bỏ luật sinh đơn vị (Unit production)",
        status="changed" if changed else "unchanged",
        changed=changed,
        input_grammar=before_snapshot,
        output_grammar=result.grammar.to_dict(),
        rule_count_before=before_count,
        rule_count_after=log.final_production_count,
        added_rules=added,
        removed_rules=removed,
        warnings=warnings,
        summary=summary,
        details={
            "original_unit_count": log.original_unit_count,
            "unit_graph": {k: list(v) for k, v in log.unit_graph.items()},
            "unit_closures": {k: list(v) for k, v in log.unit_closures.items()},
            "cycles": [list(c) for c in log.cycles],
        },
    )
    return result.grammar, diagnostic


def trace_remove_useless(grammar: Grammar) -> tuple[Grammar, CNFStepDiagnostic]:
    """Chạy bước loại bỏ ký hiệu vô ích và trả về văn phạm mới kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    before_snapshot = grammar.to_dict()
    before_count = grammar.production_count()

    result = removeUseless(grammar)
    log = result.log

    removed = _sort_changes(
        [
            DiagnosticRuleChange(
                action="removed",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=f"[{c.phase}] {c.reason}",
            )
            for c in log.removed_rules
        ]
    )

    changed = bool(removed or log.removed_variables or log.removed_terminals)
    if changed:
        summary = (
            f"Loại bỏ {len(log.removed_variables)} biến, {len(log.removed_terminals)} terminal "
            f"và {len(removed)} luật vô ích (số luật: {before_count} -> {log.rule_count_after})."
        )
    else:
        summary = "Không có ký hiệu hoặc luật sinh vô ích; văn phạm được giữ nguyên."

    diagnostic = CNFStepDiagnostic(
        step="remove_useless",
        title="Loại bỏ ký hiệu vô ích (Useless symbols)",
        status="changed" if changed else "unchanged",
        changed=changed,
        input_grammar=before_snapshot,
        output_grammar=result.grammar.to_dict(),
        rule_count_before=before_count,
        rule_count_after=log.rule_count_after,
        added_rules=[],
        removed_rules=removed,
        warnings=list(log.warnings),
        summary=summary,
        details={
            "generating_variables": list(log.generating_variables),
            "generating_iterations": [list(it) for it in log.generating_iterations],
            "non_generating_variables": list(log.non_generating_variables),
            "reachable_variables": list(log.reachable_variables),
            "reachable_terminals": list(log.reachable_terminals),
            "unreachable_variables": list(log.unreachable_variables),
            "unreachable_terminals": list(log.unreachable_terminals),
            "removed_variables": list(log.removed_variables),
            "removed_terminals": list(log.removed_terminals),
            "empty_language": log.empty_language,
        },
    )
    return result.grammar, diagnostic


def trace_replace_terminals(grammar: Grammar) -> tuple[Grammar, CNFStepDiagnostic]:
    """Chạy bước thay terminal trong luật dài và trả về văn phạm mới kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    before_snapshot = grammar.to_dict()
    before_count = grammar.production_count()

    result = replaceTerminals(grammar)
    log = result.log

    added = _sort_changes(
        [
            DiagnosticRuleChange(
                action="added",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.added_rules
        ]
    )
    removed = _sort_changes(
        [
            DiagnosticRuleChange(
                action="removed",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.removed_rules
        ]
    )

    changed = bool(added or removed or result.terminal_map)
    if changed:
        summary = (
            f"Tạo {len(log.new_variables)} biến trung gian thay terminal, "
            f"đổi {len(removed)} luật dài (số luật: {before_count} -> {log.rule_count_after})."
        )
    else:
        summary = "Không có luật dài chứa terminal cần thay thế; văn phạm được giữ nguyên."

    diagnostic = CNFStepDiagnostic(
        step="replace_terminals",
        title="Thay thế terminal trong luật dài",
        status="changed" if changed else "unchanged",
        changed=changed,
        input_grammar=before_snapshot,
        output_grammar=result.grammar.to_dict(),
        rule_count_before=before_count,
        rule_count_after=log.rule_count_after,
        added_rules=added,
        removed_rules=removed,
        warnings=[],
        summary=summary,
        details={
            "terminal_map": dict(result.terminal_map),
            "new_variables": list(log.new_variables),
        },
    )
    return result.grammar, diagnostic


def trace_binarize(grammar: Grammar) -> tuple[Grammar, CNFStepDiagnostic]:
    """Chạy bước nhị phân hóa luật dài > 2 ký hiệu và trả về văn phạm mới kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    before_snapshot = grammar.to_dict()
    before_count = grammar.production_count()

    result = binarize(grammar)
    log = result.log

    added = _sort_changes(
        [
            DiagnosticRuleChange(
                action="added",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.added_rules
        ]
    )
    removed = _sort_changes(
        [
            DiagnosticRuleChange(
                action="removed",
                lhs=c.lhs,
                rhs=c.rhs,
                reason=c.reason,
            )
            for c in log.removed_rules
        ]
    )

    changed = bool(added or removed or log.new_variables)
    if changed:
        summary = (
            f"Tách {len(removed)} luật dài bằng {len(log.new_variables)} biến trung gian "
            f"(số luật: {before_count} -> {log.rule_count_after})."
        )
    else:
        summary = "Mọi luật sinh đều có độ dài <= 2; không cần nhị phân hóa."

    diagnostic = CNFStepDiagnostic(
        step="binarize",
        title="Nhị phân hóa luật dài hơn 2 ký hiệu",
        status="changed" if changed else "unchanged",
        changed=changed,
        input_grammar=before_snapshot,
        output_grammar=result.grammar.to_dict(),
        rule_count_before=before_count,
        rule_count_after=log.rule_count_after,
        added_rules=added,
        removed_rules=removed,
        warnings=[],
        summary=summary,
        details={
            "new_variables": list(log.new_variables),
        },
    )
    return result.grammar, diagnostic


def trace_validate_cnf(grammar: Grammar) -> tuple[ValidateCNFResult, CNFStepDiagnostic]:
    """Chạy bước kiểm chứng CNF và trả về ValidateCNFResult kèm log chuẩn hóa."""
    _validate_grammar_input(grammar)

    snapshot = grammar.to_dict()
    count = grammar.production_count()

    validation = validateCNF(grammar)
    violations = [v.to_dict() for v in validation.violations]

    if validation.is_cnf:
        summary = f"Văn phạm đạt dạng chuẩn Chomsky (CNF) với {count} luật sinh hợp lệ."
    else:
        summary = (
            f"Văn phạm chưa đạt chuẩn CNF: phát hiện {len(violations)} lỗi vi phạm "
            f"trên {validation.summary.get('invalid_rules', 0)}/{count} luật."
        )

    diagnostic = CNFStepDiagnostic(
        step="validate_cnf",
        title="Kiểm chứng dạng chuẩn Chomsky (CNF)",
        status="passed" if validation.is_cnf else "failed",
        changed=False,
        input_grammar=snapshot,
        output_grammar=copy.deepcopy(snapshot),
        rule_count_before=count,
        rule_count_after=count,
        added_rules=[],
        removed_rules=[],
        warnings=list(validation.warnings),
        violations=violations,
        summary=summary,
        details={
            "is_cnf": validation.is_cnf,
            "summary": dict(validation.summary),
            "rule_checks": [rc.to_dict() for rc in validation.rule_checks],
        },
    )
    return validation, diagnostic


def _check_cfg_preconditions(grammar: Grammar) -> list[dict[str, Any]]:
    """Kiểm tra điều kiện cơ bản của CFG (start_symbol hợp lệ, V ∩ Σ = ∅) trước khi biến đổi."""
    pre_errors: list[dict[str, Any]] = []
    start = grammar.start_symbol
    total_rules = grammar.production_count()

    invalid_start = (
        not isinstance(start, str)
        or not start.strip()
        or ((total_rules > 0 or bool(grammar.variables)) and start not in grammar.variables)
    )
    if invalid_start:
        pre_errors.append(
            {
                "stage": "validate_input",
                "code": "INVALID_START_SYMBOL",
                "message": f"Ký hiệu bắt đầu '{start}' không hợp lệ hoặc chưa khai báo trong tập biến V.",
            }
        )

    overlap = sorted(grammar.variables & grammar.terminals)
    if overlap:
        joined = ", ".join(overlap)
        pre_errors.append(
            {
                "stage": "validate_input",
                "code": "OVERLAPPING_SYMBOL_SETS",
                "message": f"Tập biến V và tập terminal Σ phải rời nhau (V ∩ Σ = ∅), trùng: {joined}.",
            }
        )

    return pre_errors


def run_cnf_pipeline_with_trace(grammar: Grammar) -> CNFPipelineTrace:
    """Chạy toàn bộ pipeline CFG -> CNF kèm log, cảnh báo và kiểm chứng cuối.

    Không sửa đổi đối tượng Grammar đầu vào. Nếu gặp lỗi cấu trúc CFG đầu vào
    (V ∩ Σ ≠ ∅, start_symbol sai), lỗi thực thi bước (ValueError) hoặc lỗi kiểm
    chứng CNF, hàm ghi nhận lỗi vào trace và trả về success=False thay vì crash.
    """
    _validate_grammar_input(grammar)

    initial_snapshot = grammar.to_dict()
    pre_errors = _check_cfg_preconditions(grammar)
    if pre_errors:
        validation, val_diag = trace_validate_cnf(grammar)
        all_warnings = [f"[{val_diag.step}] {w}" for w in val_diag.warnings]
        return CNFPipelineTrace(
            success=False,
            is_cnf=False,
            input_grammar=initial_snapshot,
            output_grammar=grammar.copy(),
            steps=[val_diag],
            warnings=all_warnings,
            errors=pre_errors,
            validation=validation,
        )

    current = grammar
    steps: list[CNFStepDiagnostic] = []
    errors: list[dict[str, Any]] = []

    transform_steps = [
        ("remove_epsilon", "Loại bỏ luật sinh rỗng (ε-production)", trace_remove_epsilon),
        ("remove_unit", "Loại bỏ luật sinh đơn vị (Unit production)", trace_remove_unit),
        ("remove_useless", "Loại bỏ ký hiệu vô ích (Useless symbols)", trace_remove_useless),
        ("replace_terminals", "Thay thế terminal trong luật dài", trace_replace_terminals),
        ("binarize", "Nhị phân hóa luật dài hơn 2 ký hiệu", trace_binarize),
    ]

    for step_id, step_title, runner in transform_steps:
        try:
            current, step_diag = runner(current)
            steps.append(step_diag)
        except ValueError as exc:
            snap = current.to_dict()
            count = current.production_count()
            message = str(exc)
            steps.append(
                CNFStepDiagnostic(
                    step=step_id,
                    title=step_title,
                    status="failed",
                    changed=False,
                    input_grammar=snap,
                    output_grammar=copy.deepcopy(snap),
                    rule_count_before=count,
                    rule_count_after=count,
                    summary=f"Bước dừng do lỗi dữ liệu văn phạm: {message}",
                    details={"error": message},
                )
            )
            errors.append(
                {
                    "stage": step_id,
                    "code": "STEP_EXECUTION_ERROR",
                    "message": message,
                }
            )
            break

    validation, val_diag = trace_validate_cnf(current)
    steps.append(val_diag)

    if not validation.is_cnf:
        for violation in validation.violations:
            item = violation.to_dict()
            item["stage"] = "validate_cnf"
            errors.append(item)

    all_warnings = [
        f"[{step.step}] {warning}"
        for step in steps
        for warning in step.warnings
    ]

    success = len(errors) == 0 and validation.is_cnf
    return CNFPipelineTrace(
        success=success,
        is_cnf=validation.is_cnf,
        input_grammar=initial_snapshot,
        output_grammar=current,
        steps=steps,
        warnings=all_warnings,
        errors=errors,
        validation=validation,
    )


def convert_cfg_text_to_cnf_with_trace(
    text: str,
    start_symbol: str | None = None,
) -> CNFPipelineTrace:
    """Phân tích văn bản CFG và chạy toàn bộ pipeline chuyển đổi CNF kèm trace."""
    parsed = parseGrammar(text, start_symbol=start_symbol)
    if not parsed.success or parsed.grammar is None:
        parse_errors = [
            {**err.to_dict(), "stage": "parse_grammar"}
            for err in parsed.errors
        ]
        return CNFPipelineTrace(
            success=False,
            is_cnf=False,
            input_grammar=None,
            output_grammar=None,
            steps=[],
            warnings=[],
            errors=parse_errors,
            validation=None,
        )

    return run_cnf_pipeline_with_trace(parsed.grammar)


traceCNFPipeline = run_cnf_pipeline_with_trace
