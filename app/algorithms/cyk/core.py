"""Thuật toán CYK hoàn chỉnh dùng chỉ mục luật CNF (T14)."""

from dataclasses import dataclass
from typing import Any, Sequence

from app.algorithms.cyk.initialization import (
    CYKTable,
    CYKTraceEntry,
    TraceKey,
    initialize_cyk,
)
from app.models.grammar import EPSILON, Grammar
from app.services.tokenizer import tokenize_word


def _trace_sort_key(entry: CYKTraceEntry) -> tuple[Any, ...]:
    return (
        entry.source,
        entry.split if entry.split is not None else -1,
        entry.left_variable or "",
        entry.right_variable or "",
        entry.rule_rhs,
    )


@dataclass
class CYKResult:
    """Kết quả membership cùng bảng DP và toàn bộ backpointer."""

    accepted: bool
    table: CYKTable
    trace: dict[TraceKey, list[CYKTraceEntry]]
    start_symbol: str
    unknown_tokens: tuple[str, ...] = ()
    tokens_not_in_grammar: tuple[str, ...] = ()
    tokens_without_producer: tuple[str, ...] = ()

    @property
    def membership(self) -> str:
        return "Accepted" if self.accepted else "Rejected"

    def traces_for(
        self,
        start: int,
        length: int,
        variable: str,
    ) -> tuple[CYKTraceEntry, ...]:
        """Đọc backpointer mà không cho sửa danh sách nội bộ."""

        return tuple(
            sorted(
                self.trace.get((start, length, variable), []),
                key=_trace_sort_key,
            )
        )

    def to_dict(self) -> dict[str, Any]:
        """Xuất kết quả ổn định, tương thích JSON và giao diện."""

        trace_items = []
        for (start, length, variable), entries in sorted(self.trace.items()):
            trace_items.append(
                {
                    "start": start,
                    "length": length,
                    "variable": variable,
                    "entries": [
                        entry.to_dict()
                        for entry in sorted(entries, key=_trace_sort_key)
                    ],
                }
            )
        return {
            "accepted": self.accepted,
            "membership": self.membership,
            "start_symbol": self.start_symbol,
            "table": self.table.to_dict(),
            "trace": trace_items,
            "unknown_tokens": list(self.unknown_tokens),
            "tokens_not_in_grammar": list(self.tokens_not_in_grammar),
            "tokens_without_producer": list(self.tokens_without_producer),
        }


def run_cyk(grammar: Grammar, tokens: Sequence[str]) -> CYKResult:
    """Chạy CYK trên một grammar CNF và danh sách token đã tách.

    ``split`` trong mọi binary trace là độ dài đoạn con trái. Với ô hiện tại
    ``(start, length)``, hai ô con là ``(start, split)`` và
    ``(start + split, length - split)``.
    """

    initialized = initialize_cyk(grammar, tokens)
    table = initialized.table
    trace = initialized.trace

    for length in range(2, table.size + 1):
        for start in range(0, table.size - length + 1):
            target = table.cell(start, length)
            for split in range(1, length):
                left_cell = table.cell(start, split)
                right_cell = table.cell(start + split, length - split)

                for left_variable in sorted(left_cell):
                    for right_variable in sorted(right_cell):
                        producers = initialized.rule_index.variables_for_pair(
                            left_variable,
                            right_variable,
                        )
                        for variable in sorted(producers):
                            target.add(variable)
                            entry = CYKTraceEntry(
                                variable=variable,
                                rule_rhs=(left_variable, right_variable),
                                start=start,
                                length=length,
                                source="binary",
                                split=split,
                                left_variable=left_variable,
                                right_variable=right_variable,
                            )
                            entries = trace.setdefault(
                                (start, length, variable),
                                [],
                            )
                            if entry not in entries:
                                entries.append(entry)

    if table.size == 0:
        accepted = EPSILON in grammar.get_productions(grammar.start_symbol)
    else:
        accepted = grammar.start_symbol in table.cell(0, table.size)

    return CYKResult(
        accepted=accepted,
        table=table,
        trace=trace,
        start_symbol=grammar.start_symbol,
        unknown_tokens=initialized.unknown_tokens,
        tokens_not_in_grammar=initialized.tokens_not_in_grammar,
        tokens_without_producer=initialized.tokens_without_producer,
    )


def run_cyk_word(grammar: Grammar, word: str) -> CYKResult:
    """Tách chuỗi bằng tokenizer dùng chung rồi chạy CYK."""

    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là một đối tượng Grammar hợp lệ.")
    tokens = tokenize_word(word, terminals=grammar.terminals)
    return run_cyk(grammar, tokens)


# Alias theo tên đầu ra trong bảng phân công.
runCYK = run_cyk

