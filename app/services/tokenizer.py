"""Tokenizer cho văn phạm phi ngữ cảnh CFG và chuỗi kiểm tra CYK."""

from collections.abc import Iterable
from dataclasses import dataclass
import re


@dataclass(frozen=True)
class Token:
    """Lưu loại, giá trị và vị trí của token."""

    type: str
    value: str
    line: int
    column: int


# Quy tắc nhận diện token theo thứ tự ưu tiên (ARROW trước TERMINAL để không tách nhầm '->').
TOKEN_PATTERN = re.compile(
    r"(?P<ARROW>->|→)"
    r"|(?P<PIPE>\|)"
    r"|(?P<EPSILON>ε)"
    r"|(?P<VARIABLE>[A-Z][0-9]*(?:_[A-Z0-9]+)*'*)"
    r"|(?P<TERMINAL>id|num|[a-z0-9+\-*/()])"
    r"|(?P<WHITESPACE>[ \t]+)"
    r"|(?P<INVALID>.)"
)

DEFAULT_WORD_PATTERN = re.compile(r"id|num|.")


def tokenize_line(
    text: str,
    line_number: int = 1,
) -> list[Token]:
    """Phân tách token trên một dòng văn phạm."""

    tokens: list[Token] = []

    for match in TOKEN_PATTERN.finditer(text):
        token_type = match.lastgroup
        value = match.group()

        # Bỏ qua khoảng trắng.
        if token_type == "WHITESPACE":
            continue

        tokens.append(
            Token(
                type=token_type,
                value=value,
                line=line_number,
                column=match.start() + 1,
            )
        )

    return tokens


def tokenize(text: str) -> list[Token]:
    """Phân tách token của toàn bộ văn phạm."""

    tokens: list[Token] = []

    for line_number, line in enumerate(
        text.splitlines(),
        start=1,
    ):
        tokens.extend(
            tokenize_line(line, line_number)
        )

    return tokens


def tokenize_word(
    word: str,
    terminals: Iterable[str] | None = None,
) -> list[str]:
    """Tách chuỗi kiểm tra w thành danh sách token cho CYK.

    Quy ước thống nhất cho T13/T14 và giao diện:
    - Chuỗi rỗng, chỉ có khoảng trắng hoặc 'ε' trả về [] (chuỗi rỗng).
    - Khoảng trắng luôn là ranh giới cứng giữa các cụm token (vd: 'i d' -> ['i', 'd']).
    - Mỗi cụm không chứa khoảng trắng được tách tham lam theo token dài nhất dựa trên
      terminals (nếu có truyền), hoặc ưu tiên 'id'/'num' rồi tới từng ký tự
      (hỗ trợ cả dạng viết dính lẫn hỗn hợp như '(id + num) * id').
    """
    if not isinstance(word, str):
        raise TypeError("Chuỗi kiểm tra phải là kiểu str.")

    stripped = word.strip()
    if not stripped or stripped == "ε":
        return []

    terminal_set = {t for t in terminals if t} if terminals is not None else None
    if terminal_set is None or "−" not in terminal_set:
        stripped = stripped.replace("−", "-")

    parts = stripped.split()

    if terminal_set is not None:
        ordered = sorted(terminal_set, key=lambda t: (-len(t), t))
        if not ordered:
            return [ch for part in parts for ch in part]
        pattern = re.compile("|".join(re.escape(t) for t in ordered) + "|.")
        return [tok for part in parts for tok in pattern.findall(part)]

    return [tok for part in parts for tok in DEFAULT_WORD_PATTERN.findall(part)]
