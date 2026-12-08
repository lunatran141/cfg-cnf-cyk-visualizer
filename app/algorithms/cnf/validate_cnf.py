"""Kiểm chứng văn phạm đạt dạng chuẩn Chomsky (CNF) và chẩn đoán theo từng luật (T09)."""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

from app.models.grammar import EPSILON, Grammar, Production


class CNFViolationCode(StrEnum):
    """Mã các lỗi vi phạm dạng chuẩn Chomsky."""

    INVALID_LHS = "INVALID_LHS"
    UNDECLARED_SYMBOL = "UNDECLARED_SYMBOL"
    INVALID_START_SYMBOL = "INVALID_START_SYMBOL"
    OVERLAPPING_SYMBOL_SETS = "OVERLAPPING_SYMBOL_SETS"
    EPSILON_NOT_START = "EPSILON_NOT_START"
    START_ON_RHS_WITH_EPSILON = "START_ON_RHS_WITH_EPSILON"
    UNIT_PRODUCTION = "UNIT_PRODUCTION"
    TERMINAL_IN_BINARY = "TERMINAL_IN_BINARY"
    LONG_RHS = "LONG_RHS"


def _format_rhs(rhs: Production) -> str:
    if rhs == EPSILON:
        return "ε"
    return " ".join(rhs)


def _format_rule(lhs: str, rhs: Production) -> str:
    return f"{lhs} -> {_format_rhs(rhs)}"


def _validate_grammar_input(grammar: object) -> None:
    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là một đối tượng Grammar hợp lệ.")


def _find_rules_with_symbol_on_rhs(grammar: Grammar, target: str) -> list[str]:
    found = []
    for lhs in sorted(grammar.productions.keys()):
        for rhs in sorted(grammar.get_productions(lhs)):
            if target in rhs:
                found.append(_format_rule(lhs, rhs))
    return found


@dataclass(frozen=True)
class CNFViolation:
    """Thông tin một lỗi vi phạm CNF trên một luật hoặc ở cấp văn phạm."""

    code: CNFViolationCode
    lhs: str
    rhs: Production | None
    message: str
    suggestion: str
    fix_step: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "code": self.code.value,
            "lhs": self.lhs,
            "rhs": None if self.rhs is None else list(self.rhs),
            "rule": None if self.rhs is None else _format_rule(self.lhs, self.rhs),
            "message": self.message,
            "suggestion": self.suggestion,
            "fix_step": self.fix_step,
        }


@dataclass(frozen=True)
class CNFRuleCheck:
    """Kết quả kiểm tra dạng chuẩn CNF cho một luật sinh."""

    lhs: str
    rhs: Production
    form: str
    codes: tuple[CNFViolationCode, ...] = ()

    @property
    def is_valid(self) -> bool:
        return len(self.codes) == 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "lhs": self.lhs,
            "rhs": list(self.rhs),
            "rule": _format_rule(self.lhs, self.rhs),
            "form": self.form,
            "is_valid": self.is_valid,
            "codes": [code.value for code in self.codes],
        }


@dataclass
class ValidateCNFResult:
    """Kết quả tổng hợp sau khi chạy kiểm chứng CNF."""

    is_cnf: bool
    violations: list[CNFViolation] = field(default_factory=list)
    rule_checks: list[CNFRuleCheck] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    summary: dict[str, int] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {
            "step": "validate_cnf",
            "is_cnf": self.is_cnf,
            "summary": dict(self.summary),
            "violations": [v.to_dict() for v in self.violations],
            "rule_checks": [rc.to_dict() for rc in self.rule_checks],
            "warnings": list(self.warnings),
        }


def validate_cnf(grammar: Grammar) -> ValidateCNFResult:
    """Kiểm tra văn phạm CFG có đúng dạng chuẩn Chomsky (CNF) hay không.

    Áp dụng chuẩn Hopcroft:
    - A -> B C với A, B, C thuộc V.
    - A -> a với A thuộc V, a thuộc Σ.
    - Ngoại lệ S -> ε chỉ hợp lệ khi S không xuất hiện ở vế phải luật nào.
      Nếu không có S -> ε thì S vẫn được phép xuất hiện ở vế phải.
    - Văn phạm rỗng (không có luật) được coi là hợp lệ kèm cảnh báo.
    """
    _validate_grammar_input(grammar)

    start = grammar.start_symbol
    known_symbols = grammar.variables | grammar.terminals
    total_rules = grammar.production_count()
    has_start_epsilon = isinstance(start, str) and EPSILON in grammar.get_productions(start)
    rules_with_start = (
        _find_rules_with_symbol_on_rhs(grammar, start)
        if has_start_epsilon
        else []
    )

    violations: list[CNFViolation] = []
    rule_checks: list[CNFRuleCheck] = []
    warnings: list[str] = []

    binary_rules = 0
    terminal_rules = 0
    start_epsilon_rules = 0
    invalid_rules = 0

    invalid_start = (
        not isinstance(start, str)
        or not start.strip()
        or ((total_rules > 0 or bool(grammar.variables)) and start not in grammar.variables)
    )
    if invalid_start:
        start_label = start if isinstance(start, str) else repr(start)
        if not isinstance(start, str) or not start.strip():
            msg = "Ký hiệu bắt đầu (start_symbol) không được rỗng hoặc sai kiểu."
        else:
            msg = f"Ký hiệu bắt đầu '{start}' chưa được khai báo trong tập biến V."
        violations.append(
            CNFViolation(
                code=CNFViolationCode.INVALID_START_SYMBOL,
                lhs=start_label,
                rhs=None,
                message=msg,
                suggestion="Kiểm tra lại start_symbol hoặc khai báo luật sinh cho biến này bằng parseGrammar.",
                fix_step="parseGrammar",
            )
        )

    overlap = sorted(grammar.variables & grammar.terminals)
    if overlap:
        joined_overlap = ", ".join(overlap)
        violations.append(
            CNFViolation(
                code=CNFViolationCode.OVERLAPPING_SYMBOL_SETS,
                lhs=joined_overlap,
                rhs=None,
                message=(
                    f"Tập biến V và tập terminal Σ phải rời nhau (V ∩ Σ = ∅), "
                    f"phát hiện ký hiệu trùng: {joined_overlap}."
                ),
                suggestion="Tách biệt hoàn toàn tên biến và tên terminal trước khi kiểm chứng (chạy parseGrammar).",
                fix_step="parseGrammar",
            )
        )

    for lhs in sorted(grammar.productions.keys()):
        for rhs in sorted(grammar.get_productions(lhs)):
            rule_codes: list[CNFViolationCode] = []
            candidate_form = "invalid"

            if lhs not in grammar.variables:
                rule_codes.append(CNFViolationCode.INVALID_LHS)
                violations.append(
                    CNFViolation(
                        code=CNFViolationCode.INVALID_LHS,
                        lhs=lhs,
                        rhs=rhs,
                        message=f"Vế trái '{lhs}' không nằm trong tập biến V.",
                        suggestion="Đảm bảo mọi vế trái là biến hợp lệ đã khai báo qua parseGrammar.",
                        fix_step="parseGrammar",
                    )
                )

            undeclared = []
            for sym in rhs:
                if sym not in known_symbols and sym not in undeclared:
                    undeclared.append(sym)

            if undeclared:
                joined = ", ".join(f"'{s}'" for s in undeclared)
                rule_codes.append(CNFViolationCode.UNDECLARED_SYMBOL)
                violations.append(
                    CNFViolation(
                        code=CNFViolationCode.UNDECLARED_SYMBOL,
                        lhs=lhs,
                        rhs=rhs,
                        message=f"Vế phải chứa ký hiệu chưa khai báo trong V ∪ Σ: {joined}.",
                        suggestion="Khai báo đầy đủ biến và terminal trước khi kiểm chứng (chạy parseGrammar).",
                        fix_step="parseGrammar",
                    )
                )

            # Kiểm tra độ dài >= 3 độc lập vì không phụ thuộc ký hiệu lạ là biến hay terminal.
            if len(rhs) >= 3:
                has_terminal = any(sym in grammar.terminals for sym in rhs)
                rule_codes.append(CNFViolationCode.LONG_RHS)
                if has_terminal:
                    violations.append(
                        CNFViolation(
                            code=CNFViolationCode.LONG_RHS,
                            lhs=lhs,
                            rhs=rhs,
                            message=f"Vế phải có độ dài {len(rhs)} (> 2) và vẫn còn terminal.",
                            suggestion=(
                                "Chạy replaceTerminals để thay terminal bằng biến trung gian, "
                                "sau đó chạy binarize để tách về độ dài 2."
                            ),
                            fix_step="replaceTerminals",
                        )
                    )
                else:
                    violations.append(
                        CNFViolation(
                            code=CNFViolationCode.LONG_RHS,
                            lhs=lhs,
                            rhs=rhs,
                            message=f"Vế phải có độ dài {len(rhs)} (> 2), vượt quá giới hạn 2 biến của CNF.",
                            suggestion="Chạy bước binarize để tách thành chuỗi các luật nhị phân A -> B C.",
                            fix_step="binarize",
                        )
                    )
            elif not undeclared:
                if len(rhs) == 0:
                    if lhs != start:
                        rule_codes.append(CNFViolationCode.EPSILON_NOT_START)
                        violations.append(
                            CNFViolation(
                                code=CNFViolationCode.EPSILON_NOT_START,
                                lhs=lhs,
                                rhs=rhs,
                                message=f"Luật {lhs} -> ε không hợp lệ vì '{lhs}' không phải ký hiệu bắt đầu '{start}'.",
                                suggestion="Chạy bước removeEpsilon để khử các luật sinh ε ở biến khác start.",
                                fix_step="removeEpsilon",
                            )
                        )
                    elif rules_with_start:
                        sample = ", ".join(rules_with_start[:3])
                        if len(rules_with_start) > 3:
                            sample += f" (và {len(rules_with_start) - 3} luật khác)"
                        rule_codes.append(CNFViolationCode.START_ON_RHS_WITH_EPSILON)
                        violations.append(
                            CNFViolation(
                                code=CNFViolationCode.START_ON_RHS_WITH_EPSILON,
                                lhs=lhs,
                                rhs=rhs,
                                message=(
                                    f"Văn phạm có {start} -> ε nhưng '{start}' vẫn xuất hiện ở vế phải: {sample}."
                                ),
                                suggestion=(
                                    "Chạy addFreshStart (hoặc removeEpsilon) để tạo ký hiệu bắt đầu mới "
                                    "không xuất hiện ở vế phải."
                                ),
                                fix_step="addFreshStart",
                            )
                        )
                    else:
                        candidate_form = "S -> ε"
                elif len(rhs) == 1:
                    if rhs[0] in grammar.terminals:
                        candidate_form = "A -> a"
                    else:
                        rule_codes.append(CNFViolationCode.UNIT_PRODUCTION)
                        violations.append(
                            CNFViolation(
                                code=CNFViolationCode.UNIT_PRODUCTION,
                                lhs=lhs,
                                rhs=rhs,
                                message=f"Luật {lhs} -> {rhs[0]} là luật đơn vị (vế phải chỉ gồm 1 biến).",
                                suggestion="Chạy bước removeUnit để thay thế luật đơn vị bằng unit-closure.",
                                fix_step="removeUnit",
                            )
                        )
                elif len(rhs) == 2:
                    if rhs[0] in grammar.variables and rhs[1] in grammar.variables:
                        candidate_form = "A -> BC"
                    else:
                        terms = [s for s in rhs if s in grammar.terminals]
                        joined = ", ".join(f"'{t}'" for t in terms)
                        rule_codes.append(CNFViolationCode.TERMINAL_IN_BINARY)
                        violations.append(
                            CNFViolation(
                                code=CNFViolationCode.TERMINAL_IN_BINARY,
                                lhs=lhs,
                                rhs=rhs,
                                message=f"Luật độ dài 2 chứa terminal {joined} ở vế phải.",
                                suggestion="Chạy bước replaceTerminals để thay terminal bằng biến trung gian T -> a.",
                                fix_step="replaceTerminals",
                            )
                        )

            if rule_codes:
                form = "invalid"
                invalid_rules += 1
            else:
                form = candidate_form
                if form == "A -> BC":
                    binary_rules += 1
                elif form == "A -> a":
                    terminal_rules += 1
                elif form == "S -> ε":
                    start_epsilon_rules += 1

            rule_checks.append(
                CNFRuleCheck(
                    lhs=lhs,
                    rhs=rhs,
                    form=form,
                    codes=tuple(rule_codes),
                )
            )

    if total_rules == 0:
        if violations:
            warnings.append("Văn phạm không có luật sinh nào (ngôn ngữ rỗng).")
        else:
            warnings.append(
                "Văn phạm không có luật sinh nào (ngôn ngữ rỗng); được coi là CNF hợp lệ và CYK sẽ từ chối mọi chuỗi."
            )
    else:
        empty_vars = sorted(
            var for var in grammar.variables if not grammar.productions.get(var)
        )
        if empty_vars:
            warnings.append(
                f"Các biến chưa có luật sinh: {', '.join(empty_vars)}. "
                "Nên chạy removeUseless để loại ký hiệu vô ích."
            )

    valid_rules = binary_rules + terminal_rules + start_epsilon_rules
    summary = {
        "total_rules": total_rules,
        "valid_rules": valid_rules,
        "binary_rules": binary_rules,
        "terminal_rules": terminal_rules,
        "start_epsilon_rules": start_epsilon_rules,
        "invalid_rules": invalid_rules,
        "violation_count": len(violations),
    }

    return ValidateCNFResult(
        is_cnf=len(violations) == 0,
        violations=violations,
        rule_checks=rule_checks,
        warnings=warnings,
        summary=summary,
    )


validateCNF = validate_cnf
