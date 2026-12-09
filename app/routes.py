"""Định nghĩa các HTTP route và API endpoints của ứng dụng."""

from typing import Any

from flask import Blueprint, jsonify, render_template, request

from app.algorithms.cnf import (
    binarize,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    validateCNF,
)
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar
from app.services.tokenizer import tokenize_word

# Blueprint giúp tách route khỏi phần khởi tạo ứng dụng.
main_bp = Blueprint("main", __name__)


def _format_grammar_rules(grammar: Grammar) -> list[str]:
    """Định dạng danh sách luật sinh của Grammar để hiển thị trên giao diện."""
    ordered_lhs = sorted(
        grammar.productions.keys(),
        key=lambda var: (0 if var == grammar.start_symbol else 1, var),
    )
    lines: list[str] = []
    for lhs in ordered_lhs:
        rules = sorted(grammar.get_productions(lhs))
        if not rules:
            continue
        rhs_parts = ["ε" if rhs == EPSILON else " ".join(rhs) for rhs in rules]
        lines.append(f"{lhs} → {' | '.join(rhs_parts)}")
    return lines


def _extract_payload() -> tuple[str, str | None, str]:
    """Đọc và chuẩn hóa payload JSON từ request."""
    data: dict[str, Any] = request.get_json(silent=True) or {}
    grammar_text = data.get("grammar", "")
    start_symbol_raw = data.get("start_symbol")
    word_raw = data.get("word", "")

    if not isinstance(grammar_text, str):
        grammar_text = ""
    if not isinstance(word_raw, str):
        word_raw = ""

    start_symbol: str | None = None
    if isinstance(start_symbol_raw, str) and start_symbol_raw.strip():
        start_symbol = start_symbol_raw.strip()

    return grammar_text, start_symbol, word_raw


def _run_cnf_pipeline(grammar: Grammar) -> dict[str, Any]:
    """Chạy toàn bộ pipeline chuẩn hóa CFG -> CNF và kiểm chứng bằng validateCNF."""
    eps_res = removeEpsilon(grammar)
    unit_res = removeUnit(eps_res.grammar)
    useless_res = removeUseless(unit_res.grammar)
    term_res = replaceTerminals(useless_res.grammar)
    bin_res = binarize(term_res.grammar)
    val_res = validateCNF(bin_res.grammar)

    return {
        "cnf_grammar": bin_res.grammar.to_dict(),
        "cnf_formatted_rules": _format_grammar_rules(bin_res.grammar),
        "cnf_production_count": bin_res.grammar.production_count(),
        "is_cnf": val_res.is_cnf,
        "validation": val_res.to_dict(),
        "steps": [
            {
                "id": "remove_epsilon",
                "title": "Bước 1: Loại bỏ ε-production (T04)",
                "rule_count_before": eps_res.log.rule_count_before,
                "rule_count_after": eps_res.log.rule_count_after,
                "formatted_rules": _format_grammar_rules(eps_res.grammar),
                "log": eps_res.log.to_dict(),
            },
            {
                "id": "remove_unit",
                "title": "Bước 2: Loại bỏ luật đơn vị (T06)",
                "rule_count_before": unit_res.log.initial_production_count,
                "rule_count_after": unit_res.log.final_production_count,
                "formatted_rules": _format_grammar_rules(unit_res.grammar),
                "log": unit_res.log.to_dict(),
            },
            {
                "id": "remove_useless",
                "title": "Bước 3: Loại bỏ ký hiệu vô ích (T07)",
                "rule_count_before": useless_res.log.rule_count_before,
                "rule_count_after": useless_res.log.rule_count_after,
                "formatted_rules": _format_grammar_rules(useless_res.grammar),
                "log": useless_res.log.to_dict(),
            },
            {
                "id": "replace_terminals",
                "title": "Bước 4: Thay terminal trong luật dài (T08)",
                "rule_count_before": term_res.log.rule_count_before,
                "rule_count_after": term_res.log.rule_count_after,
                "formatted_rules": _format_grammar_rules(term_res.grammar),
                "log": term_res.log.to_dict(),
            },
            {
                "id": "binarize",
                "title": "Bước 5: Nhị phân hóa luật dài (T08)",
                "rule_count_before": bin_res.log.rule_count_before,
                "rule_count_after": bin_res.log.rule_count_after,
                "formatted_rules": _format_grammar_rules(bin_res.grammar),
                "log": bin_res.log.to_dict(),
            },
        ],
    }


@main_bp.get("/")
def index():
    """Hiển thị trang chính của ứng dụng."""
    return render_template(
        "index.html",
        app_name="CFG–CNF–CYK Visualizer",
    )


@main_bp.get("/health")
def health():
    """Trả về trạng thái hoạt động cho CI và Docker."""
    return jsonify(
        {
            "service": "cfg-cnf-cyk-visualizer",
            "status": "healthy",
        }
    )


@main_bp.post("/api/parse")
def api_parse():
    """Phân tích cú pháp văn phạm CFG và trả về lỗi chi tiết theo từng dòng."""
    grammar_text, start_symbol, word_raw = _extract_payload()

    parsed = parseGrammar(grammar_text, start_symbol=start_symbol)
    if not parsed.success or parsed.grammar is None:
        return (
            jsonify(
                {
                    "success": False,
                    "errors": [err.to_dict() for err in parsed.errors],
                    "grammar": None,
                }
            ),
            400,
        )

    word_tokens = tokenize_word(word_raw, terminals=parsed.grammar.terminals)
    unknown_tokens = [
        tok for tok in word_tokens if tok not in parsed.grammar.terminals
    ]

    return jsonify(
        {
            "success": True,
            "errors": [],
            "grammar": parsed.grammar.to_dict(),
            "production_count": parsed.grammar.production_count(),
            "formatted_rules": _format_grammar_rules(parsed.grammar),
            "word": word_raw.strip(),
            "word_tokens": word_tokens,
            "unknown_word_tokens": unknown_tokens,
        }
    )


@main_bp.post("/api/cnf")
def api_cnf():
    """Phân tích CFG và chuyển đổi hoàn chỉnh sang dạng chuẩn Chomsky (CNF)."""
    grammar_text, start_symbol, word_raw = _extract_payload()

    parsed = parseGrammar(grammar_text, start_symbol=start_symbol)
    if not parsed.success or parsed.grammar is None:
        return (
            jsonify(
                {
                    "success": False,
                    "errors": [err.to_dict() for err in parsed.errors],
                    "grammar": None,
                }
            ),
            400,
        )

    word_tokens = tokenize_word(word_raw, terminals=parsed.grammar.terminals)
    unknown_tokens = [
        tok for tok in word_tokens if tok not in parsed.grammar.terminals
    ]
    cnf_data = _run_cnf_pipeline(parsed.grammar)

    return jsonify(
        {
            "success": True,
            "errors": [],
            "grammar": parsed.grammar.to_dict(),
            "production_count": parsed.grammar.production_count(),
            "formatted_rules": _format_grammar_rules(parsed.grammar),
            "word": word_raw.strip(),
            "word_tokens": word_tokens,
            "unknown_word_tokens": unknown_tokens,
            **cnf_data,
        }
    )


@main_bp.post("/api/cyk")
def api_cyk():
    """Kiểm tra đầu vào, chuẩn hóa CNF và chuẩn bị dữ liệu cho thuật toán CYK."""
    grammar_text, start_symbol, word_raw = _extract_payload()

    parsed = parseGrammar(grammar_text, start_symbol=start_symbol)
    if not parsed.success or parsed.grammar is None:
        return (
            jsonify(
                {
                    "success": False,
                    "errors": [err.to_dict() for err in parsed.errors],
                    "grammar": None,
                }
            ),
            400,
        )

    if not word_raw.strip():
        return (
            jsonify(
                {
                    "success": False,
                    "errors": [
                        {
                            "line": 0,
                            "column": 0,
                            "code": "EMPTY_WORD",
                            "content": "",
                            "message": "Vui lòng nhập chuỗi cần kiểm tra (hoặc nhập ε cho chuỗi rỗng).",
                            "suggestion": "Nhập chuỗi terminal thuộc Σ, ví dụ: baaba hoặc ε.",
                        }
                    ],
                    "grammar": parsed.grammar.to_dict(),
                }
            ),
            400,
        )

    word_tokens = tokenize_word(word_raw, terminals=parsed.grammar.terminals)
    unknown_tokens = [
        tok for tok in word_tokens if tok not in parsed.grammar.terminals
    ]
    cnf_data = _run_cnf_pipeline(parsed.grammar)

    return jsonify(
        {
            "success": True,
            "errors": [],
            "grammar": parsed.grammar.to_dict(),
            "production_count": parsed.grammar.production_count(),
            "formatted_rules": _format_grammar_rules(parsed.grammar),
            "word": word_raw.strip(),
            "word_tokens": word_tokens,
            "unknown_word_tokens": unknown_tokens,
            "cyk_implemented": False,
            "cyk_message": (
                "Văn phạm đã được parse và chuẩn hóa sang CNF hợp lệ. "
                "Bảng quy hoạch động CYK và Parse Tree sẽ được tích hợp ở các task tiếp theo."
            ),
            **cnf_data,
        }
    )
