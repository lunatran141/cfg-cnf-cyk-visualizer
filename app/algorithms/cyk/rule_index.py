"""Lập chỉ mục luật CNF để phục vụ thuật toán CYK (T11)."""

from dataclasses import dataclass, field
from typing import Any

from app.algorithms.cnf import validateCNF
from app.models.grammar import Grammar


@dataclass
class CNFRuleIndex:
    """Hai bảng tra cứu ngược từ vế phải sang các biến vế trái.

    ``terminal_index[a]`` chứa các biến A có luật A -> a.
    ``pair_index[(B, C)]`` chứa các biến A có luật A -> B C.
    """

    terminal_index: dict[str, set[str]] = field(default_factory=dict)
    pair_index: dict[tuple[str, str], set[str]] = field(default_factory=dict)

    @property
    def terminalIndex(self) -> dict[str, set[str]]:
        """Alias tương thích với tên đầu ra được ghi trong bảng phân công."""

        return self.terminal_index

    @property
    def pairIndex(self) -> dict[tuple[str, str], set[str]]:
        """Alias tương thích với tên đầu ra được ghi trong bảng phân công."""

        return self.pair_index

    def variables_for_terminal(self, terminal: str) -> set[str]:
        """Trả về các biến sinh terminal; không có thì trả tập rỗng."""

        return set(self.terminal_index.get(terminal, set()))

    def variables_for_pair(self, left: str, right: str) -> set[str]:
        """Trả về các biến sinh cặp biến; không có thì trả tập rỗng."""

        return set(self.pair_index.get((left, right), set()))

    def to_dict(self) -> dict[str, Any]:
        """Chuyển chỉ mục thành dữ liệu ổn định, tương thích JSON."""

        return {
            "terminal_index": {
                terminal: sorted(variables)
                for terminal, variables in sorted(self.terminal_index.items())
            },
            "pair_index": [
                {
                    "left": left,
                    "right": right,
                    "variables": sorted(variables),
                }
                for (left, right), variables in sorted(self.pair_index.items())
            ],
        }


def build_cnf_index(grammar: Grammar) -> CNFRuleIndex:
    """Tạo chỉ mục tra cứu từ một văn phạm đã đạt CNF.

    Hàm không thay đổi ``grammar`` đầu vào. Văn phạm sai CNF bị từ chối
    bằng ``ValueError`` kèm các mã vi phạm do T09 cung cấp. Ngoại lệ
    ``S -> epsilon`` hợp lệ không thuộc hai loại luật cần lập chỉ mục.
    """

    if not isinstance(grammar, Grammar):
        raise TypeError("Đầu vào phải là một đối tượng Grammar hợp lệ.")

    validation = validateCNF(grammar)
    if not validation.is_cnf:
        violation_codes = sorted(
            {violation.code.value for violation in validation.violations}
        )
        details = ", ".join(violation_codes) or "UNKNOWN_CNF_VIOLATION"
        raise ValueError(
            "Không thể tạo chỉ mục vì grammar chưa đạt CNF: "
            f"{details}."
        )

    terminal_index: dict[str, set[str]] = {}
    pair_index: dict[tuple[str, str], set[str]] = {}

    # Không sắp xếp trong bước lập chỉ mục để giữ đúng O(|P|).
    # Thứ tự chỉ được chuẩn hóa khi xuất bằng to_dict().
    for lhs in grammar.productions:
        for rhs in grammar.get_productions(lhs):
            if len(rhs) == 1:
                terminal_index.setdefault(rhs[0], set()).add(lhs)
            elif len(rhs) == 2:
                pair_index.setdefault((rhs[0], rhs[1]), set()).add(lhs)

    return CNFRuleIndex(
        terminal_index=terminal_index,
        pair_index=pair_index,
    )


# Alias theo tên đầu ra trong bảng phân công và tương thích quy ước hiện tại.
buildCNFIndex = build_cnf_index
