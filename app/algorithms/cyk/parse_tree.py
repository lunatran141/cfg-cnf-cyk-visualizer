"""Dựng cây dẫn xuất từ backpointer của thuật toán CYK (T18)."""

from dataclasses import dataclass, field
from typing import Any

from app.algorithms.cyk.core import CYKResult


@dataclass
class ParseTreeNode:
    """Một nút trong cây dẫn xuất, với các con theo thứ tự trái sang phải."""

    symbol: str
    children: list["ParseTreeNode"] = field(default_factory=list)

    @property
    def is_leaf(self) -> bool:
        """Nút không có con là nút lá."""
        return not self.children

    def to_dict(self) -> dict[str, Any]:
        """Chuyển toàn bộ cây con thành dữ liệu tương thích JSON."""
        return {
            "symbol": self.symbol,
            "children": [child.to_dict() for child in self.children],
        }

    def terminal_yield(self) -> list[str]:
        """Đọc các lá từ trái sang phải, bỏ lá epsilon."""
        if self.is_leaf:
            return [] if self.symbol == "ε" else [self.symbol]

        tokens: list[str] = []
        for child in self.children:
            tokens.extend(child.terminal_yield())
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
            children=[ParseTreeNode("ε")],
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
                or (entry.token is not None and entry.token != terminal)
            ):
                raise ValueError("Backpointer terminal không hợp lệ.")

            return ParseTreeNode(
                symbol=variable,
                children=[ParseTreeNode(terminal)],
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