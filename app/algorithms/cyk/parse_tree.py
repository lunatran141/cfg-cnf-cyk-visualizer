"""Dựng cây dẫn xuất từ backpointer của thuật toán CYK (T18)."""

from dataclasses import dataclass, field
from typing import Any

from app.algorithms.cyk.core import CYKResult


@dataclass
class ParseTreeNode:
    """Nút cây và thông tin truy vết phục vụ giao diện T19."""

    symbol: str
    children: list["ParseTreeNode"] = field(default_factory=list)
    start: int | None = None
    length: int | None = None
    split: int | None = None
    rule_rhs: tuple[str, ...] | None = None
    source: str | None = None
    left_cell: dict[str, Any] | None = None
    right_cell: dict[str, Any] | None = None
    alternatives_count: int = 0

    @property
    def is_leaf(self) -> bool:
        return not self.children

    def to_dict(self) -> dict[str, Any]:
        return {
            "symbol": self.symbol,
            "children": [child.to_dict() for child in self.children],
            "start": self.start,
            "length": self.length,
            "split": self.split,
            "rule_lhs": self.symbol if self.rule_rhs is not None else None,
            "rule_rhs": list(self.rule_rhs) if self.rule_rhs is not None else None,
            "source": self.source,
            "left_cell": dict(self.left_cell) if self.left_cell is not None else None,
            "right_cell": dict(self.right_cell) if self.right_cell is not None else None,
            "is_leaf": self.is_leaf,
            "alternatives_count": self.alternatives_count,
        }

    def terminal_yield(self) -> list[str]:
        tokens: list[str] = []

        def collect(node: "ParseTreeNode") -> None:
            if node.is_leaf:
                if node.symbol != "ε":
                    tokens.append(node.symbol)
                return
            for child in node.children:
                collect(child)

        collect(self)
        return tokens


def build_parse_tree(result: CYKResult) -> ParseTreeNode | None:
    """Dựng một cây dẫn xuất CNF từ kết quả CYK.

    Rejected trả về None.
    Với grammar mơ hồ, chọn backpointer đầu tiên theo thứ tự
    xác định của CYKResult.traces_for().

    Hàm đệ quy dùng đoạn [i, j], đánh số từ 1 theo slide.
    Khi đọc bảng CYK, ánh xạ sang (start, length):
        start = i - 1
        length = j - i + 1
    """
    if not isinstance(result, CYKResult):
        raise TypeError("result phải là một đối tượng CYKResult.")

    if not result.accepted:
        return None

    start_symbol = result.start_symbol
    tokens = result.table.tokens
    n = result.table.size

    # Chuỗi rỗng Accepted: gốc có một lá epsilon.
    # Trường hợp này không có ô bảng hay backpointer để truy vết.
    if n == 0:
        return ParseTreeNode(
            symbol=start_symbol,
            children=[ParseTreeNode("ε", length=0, source="token")],
            length=0,
            rule_rhs=(),
            source="epsilon",
            alternatives_count=1,
        )

    def build(i: int, j: int, variable: str) -> ParseTreeNode:
        """Dựng cây con có gốc variable, sinh đoạn token từ i đến j."""
        start = i - 1
        length = j - i + 1

        if variable not in result.table.cell(start, length):
            raise ValueError(
                f"Biến {variable} không nằm trong ô cho đoạn [{i}, {j}]."
            )

        entries = result.traces_for(start, length, variable)
        if not entries:
            raise ValueError(
                f"Thiếu backpointer cho biến {variable} "
                f"tại đoạn [{i}, {j}]."
            )

        # traces_for() đã sắp xếp các lựa chọn một cách xác định.
        entry = entries[0]

        if (
            entry.variable != variable
            or entry.start != start
            or entry.length != length
        ):
            raise ValueError("Backpointer không khớp với ô đang truy vết.")

        # Trường hợp cơ sở: A -> a.
        if entry.source == "terminal":
            terminal = tokens[start]

            if (
                length != 1
                or entry.rule_rhs != (terminal,)
                or entry.token != terminal
            ):
                raise ValueError("Backpointer terminal không hợp lệ.")

            return ParseTreeNode(
                symbol=variable,
                children=[ParseTreeNode(terminal, start=start, length=1, source="token")],
                start=start,
                length=length,
                rule_rhs=entry.rule_rhs,
                source=entry.source,
                alternatives_count=len(entries),
            )

        # Trường hợp đệ quy: A -> B C.
        if entry.source == "binary":
            split = entry.split
            left_variable = entry.left_variable
            right_variable = entry.right_variable

            if (
                isinstance(split, bool)
                or not isinstance(split, int)
                or not 1 <= split < length
                or left_variable is None
                or right_variable is None
                or entry.rule_rhs != (left_variable, right_variable)
            ):
                raise ValueError("Backpointer nhị phân không hợp lệ.")

            # split là độ dài đoạn trái trong code CYK.
            # k là vị trí cắt theo slide: [i, k] và [k + 1, j].
            k = i + split - 1

            left_tree = build(i, k, left_variable)
            right_tree = build(k + 1, j, right_variable)

            return ParseTreeNode(
                symbol=variable,
                children=[left_tree, right_tree],
                start=start,
                length=length,
                split=split,
                rule_rhs=entry.rule_rhs,
                source=entry.source,
                left_cell={"start": start, "length": split, "variable": left_variable},
                right_cell={
                    "start": start + split,
                    "length": length - split,
                    "variable": right_variable,
                },
                alternatives_count=len(entries),
            )

        raise ValueError(
            f"Nguồn backpointer không được hỗ trợ: {entry.source}."
        )

    tree = build(1, n, start_symbol)

    # Kiểm tra cây dựng được sinh đúng chuỗi đầu vào.
    if tree.terminal_yield() != list(tokens):
        raise ValueError("Chuỗi lá của cây không khớp token đầu vào.")

    return tree


# Alias đúng tên đầu ra trong bảng phân công T18.
buildParseTree = build_parse_tree
