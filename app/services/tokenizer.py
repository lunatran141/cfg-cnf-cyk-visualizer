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
    - Nếu có khoảng trắng thì tách theo khoảng trắng (vd: 'id + num', 'i d').
    - Nếu không có khoảng trắng thì tách tham lam theo token dài nhất dựa trên
      terminals (nếu có truyền), hoặc ưu tiên 'id'/'num' rồi tới từng ký tự.
    """
    if not isinstance(word, str):
        raise TypeError("Chuỗi kiểm tra phải là kiểu str.")

    stripped = word.strip()
    if not stripped or stripped == "ε":
        return []

    if any(ch.isspace() for ch in stripped):
        return stripped.split()

    if terminals is not None:
        ordered = sorted({t for t in terminals if t}, key=lambda t: (-len(t), t))
        if not ordered:
            return list(stripped)
        pattern = re.compile("|".join(re.escape(t) for t in ordered) + "|.")
        return pattern.findall(stripped)

    return DEFAULT_WORD_PATTERN.findall(stripped)
