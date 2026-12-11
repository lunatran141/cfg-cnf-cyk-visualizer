"""Mô hình dữ liệu giải thích kết quả CYK và thống kê độ phức tạp (T17).

Module này nhận kết quả từ thuật toán CYK (``CYKResult``), văn phạm CNF
(``Grammar``) và các lỗi đầu vào (nếu có) để tạo ra dữ liệu giải thích chuẩn
JSON phục vụ API và giao diện trực quan hóa ở T19.

Lưu ý phạm vi:
- Chỉ xây dựng mô hình dữ liệu giải thích và thống kê độ phức tạp.
- Không dựng cây phân tích cú pháp (parse tree) hoặc render giao diện.
"""

from collections import deque
from dataclasses import dataclass, field
from typing import Any, Sequence

from app.algorithms.cyk.core import CYKResult
from app.algorithms.cyk.initialization import CYKTraceEntry
from app.models.grammar import EPSILON, Grammar


def _format_rule(lhs: str, rhs: tuple[str, ...]) -> str:
    """Định dạng luật sinh dạng dễ đọc."""
    if rhs == EPSILON:
        return f"{lhs} -> ε"
    return f"{lhs} -> {' '.join(rhs)}"


@dataclass(frozen=True)
class CYKComplexityStats:
    """Thống kê số liệu thực thi và ước lượng độ phức tạp của CYK."""

    n: int
    variable_count: int
    terminal_count: int
    production_count: int
    table_cells: int
    non_empty_cells: int
    split_evaluations: int
    combination_checks: int
    trace_entries_count: int
    estimated_operations: int
    theoretical_time: str = "O(n^3 * |P|)"
    theoretical_space: str = "O(n^2 * |V|)"

    def to_dict(self) -> dict[str, Any]:
        """Chuyển thống kê độ phức tạp sang dict tương thích JSON."""
        return {
            "n": self.n,
            "variable_count": self.variable_count,
            "terminal_count": self.terminal_count,
            "production_count": self.production_count,
            "table_cells": self.table_cells,
            "non_empty_cells": self.non_empty_cells,
            "split_evaluations": self.split_evaluations,
            "combination_checks": self.combination_checks,
            "trace_entries_count": self.trace_entries_count,
            "estimated_operations": self.estimated_operations,
            "theoretical_time": self.theoretical_time,
            "theoretical_space": self.theoretical_space,
        }


@dataclass(frozen=True)
class CYKKeySplit:
    """Thông tin một luật sinh / điểm chia chính giải thích kết quả Accepted."""

    variable: str
    rule: str
    rule_rhs: tuple[str, ...]
    source: str
    start: int
    length: int
    split: int | None = None
    left_cell: tuple[int, int] | None = None
    right_cell: tuple[int, int] | None = None
    left_variable: str | None = None
    right_variable: str | None = None
    left_substring: tuple[str, ...] = ()
    right_substring: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Chuyển thông tin luật/split sang dict tương thích JSON."""
        return {
            "variable": self.variable,
            "rule": self.rule,
            "rule_rhs": list(self.rule_rhs),
            "source": self.source,
            "start": self.start,
            "length": self.length,
            "split": self.split,
            "left_cell": list(self.left_cell) if self.left_cell is not None else None,
            "right_cell": list(self.right_cell) if self.right_cell is not None else None,
            "left_variable": self.left_variable,
            "right_variable": self.right_variable,
            "left_substring": list(self.left_substring),
            "right_substring": list(self.right_substring),
        }


@dataclass(frozen=True)
class CYKRejectionReason:
    """Một nguyên nhân giải thích vì sao chuỗi bị Rejected."""

    code: str
    message: str
    details: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Chuyển nguyên nhân từ chối sang dict tương thích JSON."""
        return {
            "code": self.code,
            "message": self.message,
            "details": dict(self.details),
        }


@dataclass(frozen=True)
class CYKExplanation:
    """Mô hình giải thích tổng hợp cho kết quả CYK."""

    accepted: bool
    membership: str
    start_symbol: str
    tokens: tuple[str, ...]
    top_cell_variables: tuple[str, ...]
    is_ambiguous: bool
    root_derivation_count: int
    total_derivation_count: int
    summary: str
    primary_splits: tuple[CYKKeySplit, ...]
    rejection_reasons: tuple[CYKRejectionReason, ...]
    input_errors: tuple[dict[str, Any], ...]
    complexity: CYKComplexityStats

    def to_dict(self) -> dict[str, Any]:
        """Xuất toàn bộ mô hình giải thích sang JSON contract cho API và T19."""
        return {
            "accepted": self.accepted,
            "membership": self.membership,
            "start_symbol": self.start_symbol,
            "tokens": list(self.tokens),
            "top_cell_variables": list(self.top_cell_variables),
            "is_ambiguous": self.is_ambiguous,
            "root_derivation_count": self.root_derivation_count,
            "total_derivation_count": self.total_derivation_count,
            "summary": self.summary,
            "primary_splits": [item.to_dict() for item in self.primary_splits],
            "rejection_reasons": [item.to_dict() for item in self.rejection_reasons],
            "input_errors": [dict(err) for err in self.input_errors],
            "complexity": self.complexity.to_dict(),
        }


def compute_cyk_complexity(
    cyk_result: CYKResult,
    grammar: Grammar,
) -> CYKComplexityStats:
    """Tính thống kê số ô, số phép kết hợp và ước lượng độ phức tạp CYK."""
    if not isinstance(cyk_result, CYKResult):
        raise TypeError("cyk_result phải là đối tượng CYKResult hợp lệ.")
    if not isinstance(grammar, Grammar):
        raise TypeError("grammar phải là đối tượng Grammar hợp lệ.")

    table = cyk_result.table
    n = table.size
    variable_count = len(grammar.variables)
    terminal_count = len(grammar.terminals)
    production_count = grammar.production_count()

    table_cells = n * (n + 1) // 2
    non_empty_cells = 0
    for row in table.rows:
        for cell in row:
            if cell:
                non_empty_cells += 1

    split_evaluations = n * (n * n - 1) // 6 if n >= 2 else 0

    combination_checks = 0
    for length in range(2, n + 1):
        for start in range(0, n - length + 1):
            for split in range(1, length):
                left_size = len(table.cell(start, split))
                right_size = len(table.cell(start + split, length - split))
                combination_checks += left_size * right_size

    trace_entries_count = sum(len(entries) for entries in cyk_result.trace.values())
    estimated_operations = (n ** 3) * production_count

    return CYKComplexityStats(
        n=n,
        variable_count=variable_count,
        terminal_count=terminal_count,
        production_count=production_count,
        table_cells=table_cells,
        non_empty_cells=non_empty_cells,
        split_evaluations=split_evaluations,
        combination_checks=combination_checks,
        trace_entries_count=trace_entries_count,
        estimated_operations=estimated_operations,
    )


def _entry_to_key_split(
    entry: CYKTraceEntry,
    tokens: tuple[str, ...],
) -> CYKKeySplit:
    """Chuyển đổi một CYKTraceEntry thành CYKKeySplit dễ đọc."""
    rule_text = _format_rule(entry.variable, entry.rule_rhs)
    if entry.source == "binary" and entry.split is not None:
        left_start = entry.start
        left_len = entry.split
        right_start = entry.start + entry.split
        right_len = entry.length - entry.split
        return CYKKeySplit(
            variable=entry.variable,
            rule=rule_text,
            rule_rhs=entry.rule_rhs,
            source="binary",
            start=entry.start,
            length=entry.length,
            split=entry.split,
            left_cell=(left_start, left_len),
            right_cell=(right_start, right_len),
            left_variable=entry.left_variable,
            right_variable=entry.right_variable,
            left_substring=tokens[left_start : left_start + left_len],
            right_substring=tokens[right_start : right_start + right_len],
        )

    return CYKKeySplit(
        variable=entry.variable,
        rule=rule_text,
        rule_rhs=entry.rule_rhs,
        source=entry.source,
        start=entry.start,
        length=entry.length,
        left_substring=tokens[entry.start : entry.start + entry.length],
    )


MAX_DERIVATION_COUNT = 1000


def _count_derivations(
    cyk_result: CYKResult,
    max_count: int = MAX_DERIVATION_COUNT,
) -> int:
    """Đếm tổng số cây dẫn xuất từ (0, n, S) có memoization và giới hạn max_count."""
    if not cyk_result.accepted:
        return 0
    n = cyk_result.table.size
    if n == 0:
        return 1

    memo: dict[tuple[int, int, str], int] = {}

    def count_for(start: int, length: int, var: str) -> int:
        key = (start, length, var)
        if key in memo:
            return memo[key]

        entries = cyk_result.traces_for(start, length, var)
        if not entries:
            memo[key] = 0
            return 0

        total = 0
        for entry in entries:
            if entry.source == "terminal":
                total += 1
            elif (
                entry.source == "binary"
                and entry.split is not None
                and entry.left_variable is not None
                and entry.right_variable is not None
            ):
                left_cnt = count_for(start, entry.split, entry.left_variable)
                right_cnt = count_for(
                    start + entry.split,
                    length - entry.split,
                    entry.right_variable,
                )
                total += left_cnt * right_cnt
            if total >= max_count:
                total = max_count
                break

        memo[key] = total
        return total

    return count_for(0, n, cyk_result.start_symbol)


def _detect_ambiguity(cyk_result: CYKResult) -> bool:
    """Kiểm tra nhánh dẫn xuất từ (0, n, S) có nhiều hơn 1 cách sinh hay không."""
    n = cyk_result.table.size
    if not cyk_result.accepted or n == 0:
        return False

    start_key = (0, n, cyk_result.start_symbol)
    queue: deque[tuple[int, int, str]] = deque([start_key])
    visited: set[tuple[int, int, str]] = {start_key}

    while queue:
        start, length, var = queue.popleft()
        entries = cyk_result.traces_for(start, length, var)
        if len(entries) > 1:
            return True

        for entry in entries:
            if entry.source == "binary" and entry.split is not None:
                if entry.left_variable is not None:
                    left_key = (start, entry.split, entry.left_variable)
                    if left_key not in visited:
                        visited.add(left_key)
                        queue.append(left_key)
                if entry.right_variable is not None:
                    right_key = (
                        start + entry.split,
                        length - entry.split,
                        entry.right_variable,
                    )
                    if right_key not in visited:
                        visited.add(right_key)
                        queue.append(right_key)

    return False


def _build_accepted_splits(cyk_result: CYKResult) -> tuple[CYKKeySplit, ...]:
    """Trích xuất các luật và điểm chia chính tại ô cuối cùng của bảng CYK."""
    n = cyk_result.table.size
    tokens = cyk_result.table.tokens
    start_symbol = cyk_result.start_symbol

    if n == 0:
        return (
            CYKKeySplit(
                variable=start_symbol,
                rule=f"{start_symbol} -> ε",
                rule_rhs=EPSILON,
                source="epsilon",
                start=0,
                length=0,
            ),
        )

    root_entries = cyk_result.traces_for(0, n, start_symbol)
    return tuple(_entry_to_key_split(entry, tokens) for entry in root_entries)


def _build_rejection_reasons(
    cyk_result: CYKResult,
    grammar: Grammar,
    input_errors: tuple[dict[str, Any], ...],
) -> tuple[CYKRejectionReason, ...]:
    """Phân tích và trả về danh sách nguyên nhân khiến chuỗi bị Rejected."""
    reasons: list[CYKRejectionReason] = []
    table = cyk_result.table
    n = table.size
    start_symbol = cyk_result.start_symbol

    if input_errors:
        reasons.append(
            CYKRejectionReason(
                code="INPUT_ERROR",
                message=f"Đầu vào có {len(input_errors)} lỗi cần sửa trước khi đánh giá CYK.",
                details={"error_count": len(input_errors)},
            )
        )

    if n == 0:
        reasons.append(
            CYKRejectionReason(
                code="EMPTY_STRING_NOT_ACCEPTED",
                message=(
                    f"Chuỗi đầu vào là chuỗi rỗng ε, nhưng văn phạm CNF không có luật "
                    f"{start_symbol} -> ε."
                ),
                details={"start_symbol": start_symbol},
            )
        )
        return tuple(reasons)

    if cyk_result.tokens_not_in_grammar:
        unknown_list = list(cyk_result.tokens_not_in_grammar)
        reasons.append(
            CYKRejectionReason(
                code="UNKNOWN_TERMINAL",
                message=(
                    "Chuỗi chứa ký hiệu kết thúc không thuộc bảng chữ cái Σ của văn phạm: "
                    + ", ".join(unknown_list)
                    + "."
                ),
                details={"tokens_not_in_grammar": unknown_list},
            )
        )

    if cyk_result.tokens_without_producer:
        no_prod_list = list(cyk_result.tokens_without_producer)
        reasons.append(
            CYKRejectionReason(
                code="NO_TERMINAL_PRODUCER",
                message=(
                    "Không có luật sinh dạng A -> a nào trong văn phạm CNF tạo ra token: "
                    + ", ".join(no_prod_list)
                    + "."
                ),
                details={"tokens_without_producer": no_prod_list},
            )
        )

    empty_base_positions = [
        {"index": idx, "token": table.tokens[idx]}
        for idx in range(n)
        if not table.cell(idx, 1)
    ]
    if empty_base_positions:
        pos_desc = ", ".join(
            f"vị trí {item['index']} ('{item['token']}')"
            for item in empty_base_positions
        )
        reasons.append(
            CYKRejectionReason(
                code="EMPTY_BASE_CELL",
                message=(
                    f"Hàng cơ sở (độ dài 1) có {len(empty_base_positions)} ô rỗng tại: "
                    f"{pos_desc}, nên không thể ghép lên ô đích (0, {n})."
                ),
                details={"empty_base_positions": empty_base_positions},
            )
        )

    top_cell = sorted(table.cell(0, n))
    if not top_cell:
        if not empty_base_positions and n >= 2:
            # Tìm độ dài lớn nhất vẫn còn ô khác rỗng để chỉ rõ tầng bị đứt chuỗi dẫn xuất.
            highest_non_empty_length = 0
            for length in range(n, 0, -1):
                if any(table.cell(start, length) for start in range(n - length + 1)):
                    highest_non_empty_length = length
                    break

            reasons.append(
                CYKRejectionReason(
                    code="NO_VALID_COMBINATION",
                    message=(
                        f"Ô đích T[0, {n}] rỗng: không tồn tại điểm chia split (1 ≤ k < {n}) "
                        f"và luật nhị phân A -> B C nào khớp được hai ô con. "
                        f"Độ dài lớn nhất sinh được biến là {highest_non_empty_length}."
                    ),
                    details={
                        "n": n,
                        "highest_non_empty_length": highest_non_empty_length,
                    },
                )
            )
    elif start_symbol not in top_cell:
        reasons.append(
            CYKRejectionReason(
                code="START_SYMBOL_MISSING",
                message=(
                    f"Ô đích T[0, {n}] sinh được tập biến {{{', '.join(top_cell)}}} "
                    f"nhưng không chứa ký hiệu bắt đầu '{start_symbol}'."
                ),
                details={
                    "start_symbol": start_symbol,
                    "top_cell_variables": top_cell,
                },
            )
        )

    if not reasons:
        reasons.append(
            CYKRejectionReason(
                code="REJECTED",
                message=f"Không thể dẫn xuất chuỗi từ ký hiệu bắt đầu '{start_symbol}'.",
                details={"start_symbol": start_symbol},
            )
        )

    return tuple(reasons)


def explain_cyk(
    cyk_result: CYKResult,
    grammar: Grammar,
    input_errors: Sequence[dict[str, Any]] | None = None,
) -> CYKExplanation:
    """Xây dựng mô hình giải thích đầy đủ từ CYKResult, Grammar và lỗi đầu vào."""
    if not isinstance(cyk_result, CYKResult):
        raise TypeError("cyk_result phải là đối tượng CYKResult hợp lệ.")
    if not isinstance(grammar, Grammar):
        raise TypeError("grammar phải là đối tượng Grammar hợp lệ.")

    normalized_errors = tuple(dict(err) for err in (input_errors or ()))
    complexity = compute_cyk_complexity(cyk_result, grammar)
    n = cyk_result.table.size
    tokens = cyk_result.table.tokens
    start_symbol = cyk_result.start_symbol

    if n == 0:
        top_vars = (start_symbol,) if cyk_result.accepted else ()
    else:
        top_vars = tuple(sorted(cyk_result.table.cell(0, n)))

    if cyk_result.accepted:
        primary_splits = _build_accepted_splits(cyk_result)
        is_ambiguous = _detect_ambiguity(cyk_result)
        root_count = len(primary_splits)
        total_count = _count_derivations(cyk_result)

        if n == 0:
            summary = (
                f"Chuỗi rỗng ε được CHẤP NHẬN (Accepted) vì văn phạm CNF có luật "
                f"{start_symbol} -> ε."
            )
        elif n == 1:
            first_rule = primary_splits[0].rule if primary_splits else f"{start_symbol} -> {tokens[0]}"
            summary = (
                f"Chuỗi '{tokens[0]}' (n = 1) được CHẤP NHẬN (Accepted) trực tiếp qua luật "
                f"{first_rule} tại ô T[0, 1]."
            )
        else:
            first_split = primary_splits[0]
            if is_ambiguous:
                count_label = (
                    f"≥ {MAX_DERIVATION_COUNT}"
                    if total_count >= MAX_DERIVATION_COUNT
                    else str(total_count)
                )
                if root_count > 1:
                    ambiguity_note = (
                        f" Văn phạm có tính mơ hồ ({root_count} cách tách tại ô đích, "
                        f"tổng {count_label} cây dẫn xuất)."
                    )
                else:
                    ambiguity_note = (
                        f" Văn phạm có tính mơ hồ ở nhánh con (1 cách tách tại ô đích, "
                        f"tổng {count_label} cây dẫn xuất)."
                    )
            else:
                ambiguity_note = ""

            summary = (
                f"Chuỗi độ dài n = {n} được CHẤP NHẬN (Accepted) vì '{start_symbol}' ∈ T[0, {n}]. "
                f"Luật/điểm chia chính: {first_split.rule} tại split = {first_split.split} "
                f"(trái: T[{first_split.left_cell[0]}, {first_split.left_cell[1]}], "
                f"phải: T[{first_split.right_cell[0]}, {first_split.right_cell[1]}])."
                f"{ambiguity_note}"
            )

        return CYKExplanation(
            accepted=True,
            membership="Accepted",
            start_symbol=start_symbol,
            tokens=tokens,
            top_cell_variables=top_vars,
            is_ambiguous=is_ambiguous,
            root_derivation_count=root_count,
            total_derivation_count=total_count,
            summary=summary,
            primary_splits=primary_splits,
            rejection_reasons=(),
            input_errors=normalized_errors,
            complexity=complexity,
        )

    rejection_reasons = _build_rejection_reasons(cyk_result, grammar, normalized_errors)
    primary_reason = rejection_reasons[0].message
    summary = f"Chuỗi độ dài n = {n} bị TỪ CHỐI (Rejected). Nguyên nhân chính: {primary_reason}"

    return CYKExplanation(
        accepted=False,
        membership="Rejected",
        start_symbol=start_symbol,
        tokens=tokens,
        top_cell_variables=top_vars,
        is_ambiguous=False,
        root_derivation_count=0,
        total_derivation_count=0,
        summary=summary,
        primary_splits=(),
        rejection_reasons=rejection_reasons,
        input_errors=normalized_errors,
        complexity=complexity,
    )


def explain_cyk_input_error(
    input_errors: Sequence[dict[str, Any]],
    start_symbol: str = "S",
    tokens: Sequence[str] = (),
) -> CYKExplanation:
    """Tạo explanation model chuẩn khi không thể chạy CYK do lỗi đầu vào."""
    normalized_errors = tuple(dict(err) for err in input_errors)
    frozen_tokens = tuple(tokens)
    n = len(frozen_tokens)
    complexity = CYKComplexityStats(
        n=n,
        variable_count=0,
        terminal_count=0,
        production_count=0,
        table_cells=0,
        non_empty_cells=0,
        split_evaluations=0,
        combination_checks=0,
        trace_entries_count=0,
        estimated_operations=0,
    )
    reason = CYKRejectionReason(
        code="INPUT_ERROR",
        message=f"Không thể chạy CYK vì đầu vào có {len(normalized_errors)} lỗi.",
        details={"error_count": len(normalized_errors)},
    )
    return CYKExplanation(
        accepted=False,
        membership="Rejected",
        start_symbol=start_symbol,
        tokens=frozen_tokens,
        top_cell_variables=(),
        is_ambiguous=False,
        root_derivation_count=0,
        total_derivation_count=0,
        summary=reason.message,
        primary_splits=(),
        rejection_reasons=(reason,),
        input_errors=normalized_errors,
        complexity=complexity,
    )


# Alias theo quy ước tên hàm trong dự án
explainCYK = explain_cyk
