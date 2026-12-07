"""Thuật toán thay thế terminal trong luật dài và nhị phân hóa (Binarization) cho CNF (T08).

Bước 1 (replaceTerminals):
    Với mọi luật sinh có vế phải độ dài >= 2, thay thế các ký hiệu kết thúc (terminal)
    bằng biến trung gian mới (tái sử dụng nếu cùng terminal) và thêm luật T -> a.

Bước 2 (binarize):
    Với mọi luật sinh có vế phải độ dài > 2 (A -> X1 X2 ... Xk, k >= 3),
    tách thành chuỗi các luật nhị phân:
        A -> X1 B1
        B1 -> X2 B2
        ...
        B_{k-2} -> X_{k-1} X_k
"""

from dataclasses import dataclass, field
from typing import Any

from app.models.grammar import EPSILON, Grammar, Production


def _validate_grammar_input(grammar: object) -> None:
    """Kiểm tra đầu vào có phải đối tượng Grammar hợp lệ không."""
    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là đối tượng Grammar.")


def _validate_rhs_symbols(lhs: str, rhs: Production, grammar: Grammar) -> None:
    """Kiểm tra mọi ký hiệu ở vế phải đều đã khai báo trong variables hoặc terminals."""
    for sym in rhs:
        if sym not in grammar.variables and sym not in grammar.terminals:
            raise ValueError(
                f"Ký hiệu '{sym}' trong luật {lhs} -> {_format_rhs(rhs)} "
                "chưa được khai báo trong variables hoặc terminals."
            )


def _format_rhs(rhs: Production) -> str:
    """Định dạng vế phải của luật sinh thành chuỗi dễ đọc."""
    if rhs == EPSILON:
        return "ε"
    return " ".join(rhs)


def _generate_unique_var(base: str, used_symbols: set[str]) -> str:
    """Sinh tên biến trung gian duy nhất chưa từng xuất hiện trong used_symbols."""
    if base not in used_symbols:
        used_symbols.add(base)
        return base

    index = 1
    while True:
        candidate = f"{base}_{index}"
        if candidate not in used_symbols:
            used_symbols.add(candidate)
            return candidate
        index += 1


def _terminal_base_name(terminal: str) -> str:
    """Tạo tên gốc gợi nhớ cho biến trung gian đại diện cho terminal."""
    cleaned = "".join(ch.upper() if ch.isalnum() else "_" for ch in terminal).strip("_")
    if not cleaned:
        return "T_SYM"
    return f"T_{cleaned}"


@dataclass(frozen=True)
class BinarizeRuleChange:
    """Ghi nhận một thay đổi luật sinh trong bước thay terminal hoặc binarization."""

    action: str
    lhs: str
    rhs: Production
    reason: str

    def to_dict(self) -> dict[str, Any]:
        """Chuyển thông tin thay đổi luật thành dữ liệu JSON."""
        return {
            "action": self.action,
            "lhs": self.lhs,
            "rhs": list(self.rhs),
            "rule": f"{self.lhs} -> {_format_rhs(self.rhs)}",
            "reason": self.reason,
        }


@dataclass
class TerminalStepLog:
    """Log chi tiết của bước thay thế terminal trong vế phải dài."""

    step: str = "replace_terminals"
    terminal_map: dict[str, str] = field(default_factory=dict)
    new_variables: list[str] = field(default_factory=list)
    rule_count_before: int = 0
    rule_count_after: int = 0
    added_rules: list[BinarizeRuleChange] = field(default_factory=list)
    removed_rules: list[BinarizeRuleChange] = field(default_factory=list)
    grammar_before: dict[str, Any] = field(default_factory=dict)
    grammar_after: dict[str, Any] = field(default_factory=dict)
    steps: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Chuyển log bước thay terminal thành dữ liệu JSON."""
        return {
            "step": self.step,
            "terminal_map": dict(self.terminal_map),
            "new_variables": list(self.new_variables),
            "rule_count_before": self.rule_count_before,
            "rule_count_after": self.rule_count_after,
            "added_rules": [c.to_dict() for c in self.added_rules],
            "removed_rules": [c.to_dict() for c in self.removed_rules],
            "grammar_before": self.grammar_before,
            "grammar_after": self.grammar_after,
            "steps": list(self.steps),
        }


@dataclass
class ReplaceTerminalsResult:
    """Kết quả của quá trình thay thế terminal trong luật dài."""

    grammar: Grammar
    terminal_map: dict[str, str] = field(default_factory=dict)
    log: TerminalStepLog = field(default_factory=TerminalStepLog)

    def to_dict(self) -> dict[str, Any]:
        """Chuyển kết quả thành dữ liệu tương thích JSON."""
        return {
            "grammar": self.grammar.to_dict(),
            "terminal_map": dict(self.terminal_map),
            "log": self.log.to_dict(),
        }


@dataclass
class BinarizeStepLog:
    """Log chi tiết của bước nhị phân hóa (binarization) các luật dài hơn 2 ký hiệu."""

    step: str = "binarize"
    new_variables: list[str] = field(default_factory=list)
    rule_count_before: int = 0
    rule_count_after: int = 0
    added_rules: list[BinarizeRuleChange] = field(default_factory=list)
    removed_rules: list[BinarizeRuleChange] = field(default_factory=list)
    grammar_before: dict[str, Any] = field(default_factory=dict)
    grammar_after: dict[str, Any] = field(default_factory=dict)
    steps: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Chuyển log bước binarize thành dữ liệu JSON."""
        return {
            "step": self.step,
            "new_variables": list(self.new_variables),
            "rule_count_before": self.rule_count_before,
            "rule_count_after": self.rule_count_after,
            "added_rules": [c.to_dict() for c in self.added_rules],
            "removed_rules": [c.to_dict() for c in self.removed_rules],
            "grammar_before": self.grammar_before,
            "grammar_after": self.grammar_after,
            "steps": list(self.steps),
        }


@dataclass
class BinarizeResult:
    """Kết quả của quá trình nhị phân hóa văn phạm."""

    grammar: Grammar
    log: BinarizeStepLog = field(default_factory=BinarizeStepLog)

    def to_dict(self) -> dict[str, Any]:
        """Chuyển kết quả thành dữ liệu tương thích JSON."""
        return {
            "grammar": self.grammar.to_dict(),
            "log": self.log.to_dict(),
        }


def replace_terminals(grammar: Grammar) -> ReplaceTerminalsResult:
    """Thay thế các terminal trong các luật sinh dài (độ dài vế phải >= 2).

    - Các luật có độ dài <= 1 (A -> a hoặc S -> ε) được giữ nguyên.
    - Với các luật có độ dài >= 2, mọi terminal t xuất hiện ở vế phải được thay
      bằng một biến trung gian duy nhất T_t (tái sử dụng nếu t xuất hiện nhiều lần).
    - Thêm luật mới T_t -> t cho mỗi biến trung gian được tạo.
    """
    _validate_grammar_input(grammar)

    used_symbols: set[str] = set(grammar.variables) | set(grammar.terminals)
    terminal_map: dict[str, str] = {}
    new_variables: list[str] = []
    added_rules: list[BinarizeRuleChange] = []
    removed_rules: list[BinarizeRuleChange] = []
    steps_log: list[str] = []

    new_grammar = Grammar(
        variables=set(grammar.variables),
        terminals=set(grammar.terminals),
        productions={v: set() for v in grammar.variables},
        start_symbol=grammar.start_symbol,
    )

    for lhs in sorted(grammar.productions.keys()):
        for rhs in sorted(grammar.get_productions(lhs)):
            _validate_rhs_symbols(lhs, rhs, grammar)
            if len(rhs) < 2:
                new_grammar.add_production(lhs, rhs)
                continue

            has_terminal = any(sym in grammar.terminals for sym in rhs)
            if not has_terminal:
                new_grammar.add_production(lhs, rhs)
                continue

            new_rhs_list: list[str] = []
            for sym in rhs:
                if sym in grammar.variables:
                    new_rhs_list.append(sym)
                else:
                    if sym not in terminal_map:
                        base = _terminal_base_name(sym)
                        new_var = _generate_unique_var(base, used_symbols)
                        terminal_map[sym] = new_var
                        new_variables.append(new_var)
                        new_grammar.add_production(new_var, (sym,))
                        added_rules.append(
                            BinarizeRuleChange(
                                action="added",
                                lhs=new_var,
                                rhs=(sym,),
                                reason=f"Tạo biến trung gian {new_var} cho terminal '{sym}'",
                            )
                        )
                        steps_log.append(f"Tạo biến trung gian {new_var} -> {sym}")
                    new_rhs_list.append(terminal_map[sym])

            new_rhs: Production = tuple(new_rhs_list)
            removed_rules.append(
                BinarizeRuleChange(
                    action="removed",
                    lhs=lhs,
                    rhs=rhs,
                    reason="Thay thế terminal trong luật dài",
                )
            )
            if new_rhs not in new_grammar.get_productions(lhs):
                new_grammar.add_production(lhs, new_rhs)
                added_rules.append(
                    BinarizeRuleChange(
                        action="added",
                        lhs=lhs,
                        rhs=new_rhs,
                        reason=f"Thay thế từ luật gốc {lhs} -> {_format_rhs(rhs)}",
                    )
                )
            steps_log.append(
                f"Thay thế: {lhs} -> {_format_rhs(rhs)}  ==>  {lhs} -> {_format_rhs(new_rhs)}"
            )

    if not steps_log:
        steps_log.append("Không có luật dài chứa terminal cần thay thế.")

    log = TerminalStepLog(
        terminal_map=terminal_map,
        new_variables=new_variables,
        rule_count_before=grammar.production_count(),
        rule_count_after=new_grammar.production_count(),
        added_rules=added_rules,
        removed_rules=removed_rules,
        grammar_before=grammar.to_dict(),
        grammar_after=new_grammar.to_dict(),
        steps=steps_log,
    )

    return ReplaceTerminalsResult(
        grammar=new_grammar,
        terminal_map=terminal_map,
        log=log,
    )


def binarize_productions(grammar: Grammar) -> BinarizeResult:
    """Nhị phân hóa mọi luật sinh có vế phải dài hơn 2 ký hiệu.

    Hợp đồng đầu vào (Contract):
    - Yêu cầu văn phạm đầu vào đã trải qua bước `replaceTerminals()` (các luật dài
      >= 2 ký hiệu chỉ chứa biến) nếu mục tiêu là thu được chuẩn CNF hoàn chỉnh.
    - Các luật có độ dài <= 2 được giữ nguyên.
    - Luật A -> X1 X2 ... Xk (k >= 3) được tách thành:
        A -> X1 B1
        B1 -> X2 B2
        ...
        B_{k-2} -> X_{k-1} X_k
    - Tên biến trung gian B1, B2, ... đảm bảo duy nhất, không trùng biến đã có.
    """
    _validate_grammar_input(grammar)

    used_symbols: set[str] = set(grammar.variables) | set(grammar.terminals)
    new_variables: list[str] = []
    added_rules: list[BinarizeRuleChange] = []
    removed_rules: list[BinarizeRuleChange] = []
    steps_log: list[str] = []
    counter = 1

    def next_bin_var() -> str:
        nonlocal counter
        while True:
            candidate = f"B{counter}"
            counter += 1
            if candidate not in used_symbols:
                used_symbols.add(candidate)
                return candidate

    new_grammar = Grammar(
        variables=set(grammar.variables),
        terminals=set(grammar.terminals),
        productions={v: set() for v in grammar.variables},
        start_symbol=grammar.start_symbol,
    )

    for lhs in sorted(grammar.productions.keys()):
        for rhs in sorted(grammar.get_productions(lhs)):
            _validate_rhs_symbols(lhs, rhs, grammar)
            if len(rhs) <= 2:
                new_grammar.add_production(lhs, rhs)
                continue

            removed_rules.append(
                BinarizeRuleChange(
                    action="removed",
                    lhs=lhs,
                    rhs=rhs,
                    reason=f"Luật có độ dài {len(rhs)} > 2 cần nhị phân hóa",
                )
            )

            created_chain: list[str] = []
            current_lhs = lhs
            for idx in range(len(rhs) - 2):
                next_var = next_bin_var()
                new_variables.append(next_var)
                pair: Production = (rhs[idx], next_var)
                if pair not in new_grammar.get_productions(current_lhs):
                    new_grammar.add_production(current_lhs, pair)
                    added_rules.append(
                        BinarizeRuleChange(
                            action="added",
                            lhs=current_lhs,
                            rhs=pair,
                            reason=f"Tách nhị phân từ {lhs} -> {_format_rhs(rhs)}",
                        )
                    )
                created_chain.append(f"{current_lhs} -> {_format_rhs(pair)}")
                current_lhs = next_var

            last_pair: Production = (rhs[-2], rhs[-1])
            if last_pair not in new_grammar.get_productions(current_lhs):
                new_grammar.add_production(current_lhs, last_pair)
                added_rules.append(
                    BinarizeRuleChange(
                        action="added",
                        lhs=current_lhs,
                        rhs=last_pair,
                        reason=f"Tách nhị phân từ {lhs} -> {_format_rhs(rhs)}",
                    )
                )
            created_chain.append(f"{current_lhs} -> {_format_rhs(last_pair)}")

            steps_log.append(
                f"Nhị phân hóa: {lhs} -> {_format_rhs(rhs)}  ==>  " + "; ".join(created_chain)
            )

    if not steps_log:
        steps_log.append("Không có luật dài hơn 2 ký hiệu cần nhị phân hóa.")

    log = BinarizeStepLog(
        new_variables=new_variables,
        rule_count_before=grammar.production_count(),
        rule_count_after=new_grammar.production_count(),
        added_rules=added_rules,
        removed_rules=removed_rules,
        grammar_before=grammar.to_dict(),
        grammar_after=new_grammar.to_dict(),
        steps=steps_log,
    )

    return BinarizeResult(grammar=new_grammar, log=log)


# Alias tương thích theo checklist và rubric của nhóm
replaceTerminals = replace_terminals
binarize = binarize_productions
