"""Thuật toán loại bỏ ký hiệu vô ích trong văn phạm CFG (T07)."""

from collections import deque
from dataclasses import dataclass, field

from app.models.grammar import EPSILON, Grammar, Production


def _validate_grammar_input(grammar: object) -> None:
    """Kiểm tra kiểu dữ liệu đầu vào."""
    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là một đối tượng Grammar hợp lệ.")


def _format_rhs(rhs: Production) -> str:
    """Định dạng vế phải của luật sinh."""
    if rhs == EPSILON:
        return "ε"

    return " ".join(rhs)


@dataclass(frozen=True)
class UselessRuleChange:
    """Ghi nhận luật sinh bị loại bỏ."""

    lhs: str
    rhs: Production
    reason: str
    phase: str
    action: str = "removed"

    def to_dict(self) -> dict[str, object]:
        """Chuyển thông tin thay đổi thành dữ liệu JSON."""
        return {
            "action": self.action,
            "lhs": self.lhs,
            "rhs": list(self.rhs),
            "rule": f"{self.lhs} -> {_format_rhs(self.rhs)}",
            "reason": self.reason,
            "phase": self.phase,
        }


@dataclass
class UselessStepLog:
    """Log chi tiết của quá trình loại ký hiệu vô ích."""

    step: str = "remove_useless"
    generating_variables: list[str] = field(default_factory=list)
    generating_iterations: list[list[str]] = field(default_factory=list)
    non_generating_variables: list[str] = field(default_factory=list)
    reachable_variables: list[str] = field(default_factory=list)
    reachable_terminals: list[str] = field(default_factory=list)
    unreachable_variables: list[str] = field(default_factory=list)
    unreachable_terminals: list[str] = field(default_factory=list)
    removed_variables: list[str] = field(default_factory=list)
    removed_terminals: list[str] = field(default_factory=list)
    removed_rules: list[UselessRuleChange] = field(default_factory=list)
    rule_count_before: int = 0
    rule_count_after: int = 0
    empty_language: bool = False
    grammar_before: dict[str, object] = field(default_factory=dict)
    grammar_after_generating: dict[str, object] = field(default_factory=dict)
    grammar_after: dict[str, object] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, object]:
        """Chuyển log thành dữ liệu tương thích JSON."""
        return {
            "step": self.step,
            "generating_variables": list(self.generating_variables),
            "generating_iterations": [
                list(iteration)
                for iteration in self.generating_iterations
            ],
            "non_generating_variables": list(
                self.non_generating_variables
            ),
            "reachable_variables": list(self.reachable_variables),
            "reachable_terminals": list(self.reachable_terminals),
            "unreachable_variables": list(self.unreachable_variables),
            "unreachable_terminals": list(self.unreachable_terminals),
            "removed_variables": list(self.removed_variables),
            "removed_terminals": list(self.removed_terminals),
            "removed_rules": [
                change.to_dict()
                for change in self.removed_rules
            ],
            "rule_count_before": self.rule_count_before,
            "rule_count_after": self.rule_count_after,
            "empty_language": self.empty_language,
            "grammar_before": self.grammar_before,
            "grammar_after_generating": self.grammar_after_generating,
            "grammar_after": self.grammar_after,
            "warnings": list(self.warnings),
        }


@dataclass
class RemoveUselessResult:
    """Kết quả của quá trình loại bỏ ký hiệu vô ích."""

    grammar: Grammar
    log: UselessStepLog

    def to_dict(self) -> dict[str, object]:
        """Chuyển kết quả thành dữ liệu tương thích JSON."""
        return {
            "grammar": self.grammar.to_dict(),
            "log": self.log.to_dict(),
        }


def find_generating_variables(
    grammar: Grammar,
) -> tuple[set[str], list[list[str]]]:
    """Tìm biến sinh được chuỗi terminal bằng lặp điểm cố định."""

    _validate_grammar_input(grammar)

    generating: set[str] = set()
    iterations: list[list[str]] = []

    while True:
        newly_generating: set[str] = set()

        allowed_symbols = grammar.terminals | generating

        for lhs in sorted(grammar.variables):
            if lhs in generating:
                continue

            for rhs in grammar.get_productions(lhs):

                # Epsilon cũng là một chuỗi thuộc Sigma*.
                if all(symbol in allowed_symbols for symbol in rhs):
                    newly_generating.add(lhs)
                    break

        if not newly_generating:
            break

        generating.update(newly_generating)
        iterations.append(sorted(newly_generating))

    return generating, iterations


def remove_non_generating(
    grammar: Grammar,
    generating: set[str] | None = None,
) -> Grammar:
    """Loại biến không generating và các luật sinh liên quan."""

    _validate_grammar_input(grammar)

    if generating is None:
        generating, _ = find_generating_variables(grammar)

    start = grammar.start_symbol

    # Nếu start không generating thì ngôn ngữ là tập rỗng.
    # Vẫn giữ start symbol để bảo toàn cấu trúc Grammar.
    if start not in generating:
        return Grammar(
            variables={start},
            terminals=set(),
            productions={},
            start_symbol=start,
        )

    result = Grammar(
        variables=set(generating),
        terminals=set(grammar.terminals),
        productions={},
        start_symbol=start,
    )

    allowed_symbols = generating | grammar.terminals

    for lhs in sorted(generating):
        for rhs in sorted(grammar.get_productions(lhs)):
            if all(symbol in allowed_symbols for symbol in rhs):
                result.add_production(lhs, rhs)

    return result


def find_reachable_symbols(
    grammar: Grammar,
) -> tuple[set[str], set[str]]:
    """Tìm biến và terminal reachable bằng BFS từ start symbol."""

    _validate_grammar_input(grammar)

    reachable_variables: set[str] = {grammar.start_symbol}
    reachable_terminals: set[str] = set()

    queue: deque[str] = deque([grammar.start_symbol])

    while queue:
        lhs = queue.popleft()

        for rhs in sorted(grammar.get_productions(lhs)):
            for symbol in rhs:

                if symbol in grammar.variables:
                    if symbol not in reachable_variables:
                        reachable_variables.add(symbol)
                        queue.append(symbol)

                elif symbol in grammar.terminals:
                    reachable_terminals.add(symbol)

    return reachable_variables, reachable_terminals


def remove_unreachable(grammar: Grammar) -> Grammar:
    """Loại ký hiệu không thể tiếp cận từ start symbol."""

    _validate_grammar_input(grammar)

    reachable_variables, reachable_terminals = (
        find_reachable_symbols(grammar)
    )

    result = Grammar(
        variables=set(reachable_variables),
        terminals=set(reachable_terminals),
        productions={},
        start_symbol=grammar.start_symbol,
    )

    allowed_symbols = reachable_variables | reachable_terminals

    for lhs in sorted(reachable_variables):
        for rhs in sorted(grammar.get_productions(lhs)):
            if all(symbol in allowed_symbols for symbol in rhs):
                result.add_production(lhs, rhs)

    return result


def _collect_removed_rules(
    before: Grammar,
    after: Grammar,
    phase: str,
) -> list[UselessRuleChange]:
    """Ghi nhận các luật sinh bị loại bỏ giữa hai văn phạm."""

    changes: list[UselessRuleChange] = []

    for lhs in sorted(before.productions):
        removed = (
            before.get_productions(lhs)
            - after.get_productions(lhs)
        )

        for rhs in sorted(removed):
            if phase == "non_generating":
                reason = (
                    "Luật sinh không thể tham gia sinh "
                    "chuỗi terminal từ ký hiệu bắt đầu."
                )
            else:
                reason = (
                    "Luật sinh chứa ký hiệu không thể "
                    "tiếp cận từ ký hiệu bắt đầu."
                )

            changes.append(
                UselessRuleChange(
                    lhs=lhs,
                    rhs=rhs,
                    reason=reason,
                    phase=phase,
                )
            )

    return changes


def removeUseless(grammar: Grammar) -> RemoveUselessResult:
    """Loại ký hiệu vô ích và bảo toàn ngôn ngữ của CFG.

    Giai đoạn 1: Loại ký hiệu non-generating.
    Giai đoạn 2: Loại ký hiệu unreachable.

    Không làm thay đổi Grammar đầu vào.
    """

    _validate_grammar_input(grammar)

    # Giai đoạn 1: Tìm và loại biến non-generating.
    generating, iterations = find_generating_variables(grammar)

    non_generating = grammar.variables - generating

    intermediate = remove_non_generating(grammar, generating)

    removed_generating_rules = _collect_removed_rules(
        grammar,
        intermediate,
        "non_generating",
    )

    # Giai đoạn 2: Tìm reachable trên Grammar trung gian.
    reachable_variables, reachable_terminals = (
        find_reachable_symbols(intermediate)
    )

    unreachable_variables = (
        intermediate.variables - reachable_variables
    )

    unreachable_terminals = (
        intermediate.terminals - reachable_terminals
    )

    result = remove_unreachable(intermediate)

    removed_unreachable_rules = _collect_removed_rules(
        intermediate,
        result,
        "unreachable",
    )

    # Tổng hợp ký hiệu và luật sinh bị loại bỏ.
    removed_variables = grammar.variables - result.variables
    removed_terminals = grammar.terminals - result.terminals

    empty_language = grammar.start_symbol not in generating

    warnings: list[str] = []

    if empty_language:
        warnings.append(
            "Ký hiệu bắt đầu không sinh được chuỗi terminal. "
            "Ngôn ngữ là tập rỗng."
        )

    if grammar.start_symbol not in grammar.variables:
        warnings.append(
            "Ký hiệu bắt đầu chưa xuất hiện trong tập biến V."
        )

    # Sắp xếp và lưu log để kết quả luôn xác định.
    log = UselessStepLog(
        generating_variables=sorted(generating),
        generating_iterations=iterations,
        non_generating_variables=sorted(non_generating),
        reachable_variables=sorted(reachable_variables),
        reachable_terminals=sorted(reachable_terminals),
        unreachable_variables=sorted(unreachable_variables),
        unreachable_terminals=sorted(unreachable_terminals),
        removed_variables=sorted(removed_variables),
        removed_terminals=sorted(removed_terminals),
        removed_rules=(
            removed_generating_rules + removed_unreachable_rules
        ),
        rule_count_before=grammar.production_count(),
        rule_count_after=result.production_count(),
        empty_language=empty_language,
        grammar_before=grammar.to_dict(),
        grammar_after_generating=intermediate.to_dict(),
        grammar_after=result.to_dict(),
        warnings=warnings,
    )

    return RemoveUselessResult(
        grammar=result,
        log=log,
    )


# Alias theo quy ước đặt tên hàm Python.
remove_useless_symbols = removeUseless
