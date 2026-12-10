"""Khởi tạo bảng quy hoạch động và trace cho thuật toán CYK (T13)."""

from dataclasses import dataclass, field
from typing import Any, Sequence

from app.algorithms.cyk.rule_index import CNFRuleIndex, build_cnf_index
from app.models.grammar import Grammar


TraceKey = tuple[int, int, str]


@dataclass(frozen=True)
class CYKTraceEntry:
    """Một backpointer giải thích vì sao biến xuất hiện trong một ô CYK.

    T13 tạo các entry có ``source == "terminal"``. Với trace nhị phân,
    ``split`` là **độ dài đoạn con trái**, không phải tọa độ cắt tuyệt đối:
    ``1 <= split < length``. Hai ô con tương ứng là ``(start, split)`` và
    ``(start + split, length - split)``.
    """

    variable: str
    rule_rhs: tuple[str, ...]
    start: int
    length: int
    source: str
    token: str | None = None
    split: int | None = None
    left_variable: str | None = None
    right_variable: str | None = None

    @property
    def rule_lhs(self) -> str:
        """Vế trái của luật chính là biến được thêm vào ô."""

        return self.variable

    def to_dict(self) -> dict[str, Any]:
        """Chuyển entry thành dữ liệu ổn định, tương thích JSON."""

        return {
            "variable": self.variable,
            "rule_lhs": self.rule_lhs,
            "rule_rhs": list(self.rule_rhs),
            "start": self.start,
            "length": self.length,
            "source": self.source,
            "token": self.token,
            "split": self.split,
            "left_variable": self.left_variable,
            "right_variable": self.right_variable,
        }


@dataclass
class CYKTable:
    """Bảng tam giác CYK, truy cập bằng ``cell(start, length)``.

    ``rows[length - 1][start]`` là tập biến sinh đoạn token bắt đầu tại
    ``start`` và có độ dài ``length``. Vì vậy hàng đầu tiên là hàng cơ sở.
    """

    tokens: tuple[str, ...]
    rows: list[list[set[str]]] = field(default_factory=list)

    @classmethod
    def empty(cls, tokens: Sequence[str]) -> "CYKTable":
        """Tạo bảng tam giác rỗng đúng kích thước chuỗi token."""

        frozen_tokens = tuple(tokens)
        size = len(frozen_tokens)
        rows = [
            [set() for _ in range(size - length + 1)]
            for length in range(1, size + 1)
        ]
        return cls(tokens=frozen_tokens, rows=rows)

    @property
    def size(self) -> int:
        return len(self.tokens)

    @property
    def cells(self) -> list[list[set[str]]]:
        """Alias dễ đọc cho cấu trúc các ô của bảng."""

        return self.rows

    def cell(self, start: int, length: int) -> set[str]:
        """Trả về ô ứng với đoạn ``tokens[start:start + length]``.

        Tập trả về là ô thật để T14 có thể thêm biến trong vòng lặp CYK.
        """

        if isinstance(start, bool) or not isinstance(start, int):
            raise TypeError("start phải là số nguyên.")
        if isinstance(length, bool) or not isinstance(length, int):
            raise TypeError("length phải là số nguyên.")
        if length < 1:
            raise IndexError("length phải lớn hơn hoặc bằng 1.")
        if start < 0 or start + length > self.size:
            raise IndexError("Ô CYK nằm ngoài phạm vi của chuỗi token.")
        return self.rows[length - 1][start]

    def to_dict(self) -> dict[str, Any]:
        """Xuất bảng theo từng độ dài, ổn định và tương thích JSON."""

        return {
            "tokens": list(self.tokens),
            "size": self.size,
            "rows": [
                [sorted(variables) for variables in row]
                for row in self.rows
            ],
        }


@dataclass
class CYKInitResult:
    """Kết quả khởi tạo để T14 tiếp tục điền các hàng còn lại."""

    table: CYKTable
    trace: dict[TraceKey, list[CYKTraceEntry]]
    rule_index: CNFRuleIndex
    unknown_tokens: tuple[str, ...] = ()
    tokens_not_in_grammar: tuple[str, ...] = ()
    tokens_without_producer: tuple[str, ...] = ()

    def traces_for(
        self,
        start: int,
        length: int,
        variable: str,
    ) -> tuple[CYKTraceEntry, ...]:
        """Đọc trace mà không cho bên gọi sửa danh sách nội bộ."""

        return tuple(self.trace.get((start, length, variable), []))

    def to_dict(self) -> dict[str, Any]:
        """Xuất kết quả khởi tạo thành dữ liệu tương thích JSON."""

        trace_items = []
        for (start, length, variable), entries in sorted(self.trace.items()):
            trace_items.append(
                {
                    "start": start,
                    "length": length,
                    "variable": variable,
                    "entries": [
                        entry.to_dict()
                        for entry in sorted(
                            entries,
                            key=lambda item: (
                                item.source,
                                item.split if item.split is not None else -1,
                                item.left_variable or "",
                                item.right_variable or "",
                                item.rule_rhs,
                            ),
                        )
                    ],
                }
            )
        return {
            "table": self.table.to_dict(),
            "trace": trace_items,
            "unknown_tokens": list(self.unknown_tokens),
            "tokens_not_in_grammar": list(self.tokens_not_in_grammar),
            "tokens_without_producer": list(self.tokens_without_producer),
        }


def _validate_tokens(tokens: Sequence[str]) -> tuple[str, ...]:
    if isinstance(tokens, (str, bytes)) or not isinstance(tokens, Sequence):
        raise TypeError("tokens phải là một dãy các chuỗi token.")

    frozen_tokens = tuple(tokens)
    for token in frozen_tokens:
        if not isinstance(token, str):
            raise TypeError("Mỗi token phải là một chuỗi.")
        if token == "":
            raise ValueError("Token không được là chuỗi rỗng.")
    return frozen_tokens


def initialize_cyk(
    grammar: Grammar,
    tokens: Sequence[str],
) -> CYKInitResult:
    """Tạo bảng CYK và điền hàng cơ sở từ các luật ``A -> terminal``.

    Grammar phải ở CNF; việc xác thực và lập chỉ mục được tái sử dụng từ
    T11. Terminal không xuất hiện trong chỉ mục không làm hàm thất bại: ô
    tương ứng được giữ rỗng và token được ghi theo từng lần gặp vào
    ``unknown_tokens``. Hai trường chi tiết phân biệt token ngoài bảng chữ
    cái với token đã khai báo nhưng không có luật ``A -> terminal``.
    """

    frozen_tokens = _validate_tokens(tokens)
    rule_index = build_cnf_index(grammar)
    table = CYKTable.empty(frozen_tokens)
    trace: dict[TraceKey, list[CYKTraceEntry]] = {}
    unknown_tokens: list[str] = []
    tokens_not_in_grammar: list[str] = []
    tokens_without_producer: list[str] = []

    for start, token in enumerate(frozen_tokens):
        variables = rule_index.variables_for_terminal(token)
        if not variables:
            unknown_tokens.append(token)
            if token in grammar.terminals:
                tokens_without_producer.append(token)
            else:
                tokens_not_in_grammar.append(token)
            continue

        table.cell(start, 1).update(variables)
        for variable in sorted(variables):
            entry = CYKTraceEntry(
                variable=variable,
                rule_rhs=(token,),
                start=start,
                length=1,
                source="terminal",
                token=token,
            )
            trace.setdefault((start, 1, variable), []).append(entry)

    return CYKInitResult(
        table=table,
        trace=trace,
        rule_index=rule_index,
        unknown_tokens=tuple(unknown_tokens),
        tokens_not_in_grammar=tuple(tokens_not_in_grammar),
        tokens_without_producer=tuple(tokens_without_producer),
    )


# Alias theo tên đầu ra trong bảng phân công.
initCYK = initialize_cyk

