"""Định nghĩa các HTTP route và API endpoints của ứng dụng."""

from typing import Any

from flask import Blueprint, current_app, jsonify, render_template, request

from app.algorithms.cnf import (
    binarize,
    is_unit_production,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    validateCNF,
)
from app.algorithms.cyk import (
    build_parse_tree,
    explain_cyk,
    explain_cyk_input_error,
    run_cyk,
)
from app.algorithms.cnf.remove_epsilon import find_nullable_variables
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar
from app.services.tokenizer import tokenize_word

# Blueprint giúp tách route khỏi phần khởi tạo ứng dụng.
main_bp = Blueprint("main", __name__)

MAX_GRAMMAR_LENGTH = 100_000
MAX_WORD_LENGTH = 10_000
MAX_CYK_TOKENS = 60
MAX_CNF_RULES = 2_000
MAX_EPSILON_VARIANTS = 4_096
MAX_CYK_WORK = 5_000_000


class APIInputError(ValueError):
    """Lỗi yêu cầu có thể báo lại cho người dùng mà không thành lỗi máy chủ."""

    def __init__(self, code: str, message: str, suggestion: str = "", status: int = 400):
        super().__init__(message)
        self.code = code
        self.suggestion = suggestion
        self.status = status


def _check_conversion_budget(grammar: Grammar) -> None:
    """Chặn đầu vào có thể làm nổ số nhánh epsilon trước khi chuyển đổi."""
    if grammar.production_count() > MAX_CNF_RULES:
        raise APIInputError(
            "PROCESSING_LIMIT_EXCEEDED", "Văn phạm có quá nhiều luật để trình diễn.",
            f"Dùng không quá {MAX_CNF_RULES} luật cho một lần chuyển đổi.", 413,
        )
    nullable, _ = find_nullable_variables(grammar)
    variants = 0
    for rules in grammar.productions.values():
        for rhs in rules:
            count = sum(symbol in nullable for symbol in rhs)
            # Không tính 2**count khi count đã đủ lớn để vượt ngân sách.
            if count > 12:
                variants = MAX_EPSILON_VARIANTS + 1
            else:
                variants += 2 ** count
            if variants > MAX_EPSILON_VARIANTS:
                raise APIInputError(
                    "PROCESSING_LIMIT_EXCEEDED",
                    "Văn phạm tạo quá nhiều tổ hợp khi loại luật epsilon.",
                    "Rút gọn luật dài chứa nhiều biến sinh được chuỗi rỗng.", 413,
                )


def _check_cnf_size(grammar: Grammar) -> None:
    if grammar.production_count() > MAX_CNF_RULES:
        raise APIInputError(
            "PROCESSING_LIMIT_EXCEEDED",
            "Số luật trung gian vượt giới hạn trình diễn.",
            f"Rút gọn văn phạm; giới hạn mỗi bước là {MAX_CNF_RULES} luật.", 413,
        )


def _json_error(
    status_code: int,
    code: str,
    message: str,
    suggestion: str = "",
):
    """Trả về phản hồi lỗi JSON thống nhất cho mọi API endpoint."""
    return (
        jsonify(
            {
                "success": False,
                "errors": [
                    {
                        "line": 0,
                        "column": 0,
                        "code": code,
                        "content": "",
                        "message": message,
                        "suggestion": suggestion,
                    }
                ],
                "grammar": None,
            }
        ),
        status_code,
    )


def _check_payload_limits(grammar_text: str, word_raw: str):
    """Kiểm tra giới hạn kích thước đầu vào để tránh request quá lớn."""
    if len(grammar_text) > MAX_GRAMMAR_LENGTH:
        return _json_error(
            413,
            "PAYLOAD_TOO_LARGE",
            f"Văn phạm CFG vượt quá giới hạn cho phép ({MAX_GRAMMAR_LENGTH:,} ký tự).",
            "Rút gọn văn phạm trước khi gửi lại.",
        )
    if len(word_raw) > MAX_WORD_LENGTH:
        return _json_error(
            413,
            "PAYLOAD_TOO_LARGE",
            f"Chuỗi kiểm tra vượt quá giới hạn cho phép ({MAX_WORD_LENGTH:,} ký tự).",
            "Rút gọn chuỗi kiểm tra trước khi gửi lại.",
        )
    return None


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


def _build_parse_analysis(
    grammar: Grammar,
    *,
    include_cnf_suggestion: bool = True,
) -> dict[str, Any]:
    """Phân tích đặc điểm của văn phạm CFG đã parse để giải thích dễ hiểu cho người học."""
    val_res = validateCNF(grammar)
    epsilon_rules: list[str] = []
    unit_rules: list[str] = []
    mixed_terminal_rules: list[str] = []
    long_rules: list[str] = []

    start_on_rhs = any(
        grammar.start_symbol in rhs
        for rules in grammar.productions.values()
        for rhs in rules
    )

    for lhs in sorted(grammar.productions.keys()):
        for rhs in sorted(grammar.get_productions(lhs)):
            rhs_text = "ε" if rhs == EPSILON else " ".join(rhs)
            rule_text = f"{lhs} → {rhs_text}"
            if rhs == EPSILON:
                if lhs != grammar.start_symbol or start_on_rhs:
                    epsilon_rules.append(rule_text)
            elif is_unit_production(rhs, grammar.variables):
                unit_rules.append(rule_text)
            if len(rhs) >= 2 and any(sym in grammar.terminals for sym in rhs):
                mixed_terminal_rules.append(rule_text)
            if len(rhs) > 2:
                long_rules.append(rule_text)

    notes: list[str] = [
        (
            f"Văn phạm G = (V, Σ, P, S) gồm {len(grammar.variables)} biến, "
            f"{len(grammar.terminals)} ký hiệu kết thúc và {grammar.production_count()} luật sinh, "
            f"bắt đầu từ ký hiệu '{grammar.start_symbol}'."
        )
    ]

    if val_res.is_cnf:
        notes.append(
            "Nhận xét: Văn phạm này ĐÃ ĐẠT dạng chuẩn Chomsky (CNF) — có thể chạy trực tiếp thuật toán CYK."
        )
    else:
        issues: list[str] = []
        if epsilon_rules:
            issues.append(f"{len(epsilon_rules)} luật rỗng ε ({', '.join(epsilon_rules)})")
        if unit_rules:
            issues.append(f"{len(unit_rules)} luật đơn vị ({', '.join(unit_rules)})")
        if mixed_terminal_rules:
            issues.append(f"{len(mixed_terminal_rules)} luật dài chứa terminal ({', '.join(mixed_terminal_rules)})")
        if long_rules:
            issues.append(f"{len(long_rules)} luật dài hơn 2 ký hiệu ({', '.join(long_rules)})")
        if issues:
            prefix = (
                "Nhận xét: Văn phạm CHƯA đạt chuẩn CNF vì còn: "
                if include_cnf_suggestion
                else "Nhận xét: Văn phạm gốc chưa đạt chuẩn CNF vì còn: "
            )
            notes.append(prefix + "; ".join(issues) + ".")
            if include_cnf_suggestion:
                notes.append(
                    "Đề xuất: Nhấn 'Chuyển sang CNF' để xem lời giải chi tiết từng bước giản lược và chuẩn hóa."
                )
        else:
            if include_cnf_suggestion:
                notes.append(
                    "Nhận xét: Văn phạm chưa đạt chuẩn CNF hoàn toàn — nhấn 'Chuyển sang CNF' để chuẩn hóa."
                )
            else:
                notes.append("Nhận xét: Văn phạm gốc chưa đạt chuẩn CNF hoàn toàn.")

    return {
        "is_already_cnf": val_res.is_cnf,
        "epsilon_rules": epsilon_rules,
        "unit_rules": unit_rules,
        "mixed_terminal_rules": mixed_terminal_rules,
        "long_rules": long_rules,
        "notes": notes,
    }


def _extract_payload() -> tuple[str, str | None, str]:
    """Đọc và chuẩn hóa payload JSON từ request."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise APIInputError(
            "INVALID_JSON", "Nội dung yêu cầu phải là một đối tượng JSON hợp lệ.",
            "Gửi object có các trường grammar, start_symbol và word.",
        )
    grammar_text = data.get("grammar", "")
    start_symbol_raw = data.get("start_symbol")
    word_raw = data.get("word", "")

    if (not isinstance(grammar_text, str) or not isinstance(word_raw, str) or
            (start_symbol_raw is not None and not isinstance(start_symbol_raw, str))):
        raise APIInputError(
            "INVALID_INPUT_TYPE", "Văn phạm, chuỗi và ký hiệu bắt đầu phải là văn bản.",
            "grammar và word dùng chuỗi; start_symbol dùng chuỗi hoặc null.",
        )

    start_symbol: str | None = None
    if isinstance(start_symbol_raw, str) and start_symbol_raw.strip():
        start_symbol = start_symbol_raw.strip()

    return grammar_text, start_symbol, word_raw


def _run_cnf_pipeline_with_grammar(grammar: Grammar) -> tuple[Grammar, dict[str, Any]]:
    """Chạy pipeline CFG -> CNF và trả về cả đối tượng Grammar CNF lẫn dict kết quả."""
    _check_conversion_budget(grammar)
    eps_res = removeEpsilon(grammar)
    _check_cnf_size(eps_res.grammar)
    unit_res = removeUnit(eps_res.grammar)
    _check_cnf_size(unit_res.grammar)
    useless_res = removeUseless(unit_res.grammar)
    term_res = replaceTerminals(useless_res.grammar)
    _check_cnf_size(term_res.grammar)
    bin_res = binarize(term_res.grammar)
    _check_cnf_size(bin_res.grammar)
    val_res = validateCNF(bin_res.grammar)

    return bin_res.grammar, _build_cnf_payload(
        eps_res, unit_res, useless_res, term_res, bin_res, val_res
    )


def _run_cnf_pipeline(grammar: Grammar) -> dict[str, Any]:
    """Chạy toàn bộ pipeline chuẩn hóa CFG -> CNF và tạo giải thích tự luận chi tiết."""
    _, payload = _run_cnf_pipeline_with_grammar(grammar)
    return payload


def _build_cnf_payload(
    eps_res: Any,
    unit_res: Any,
    useless_res: Any,
    term_res: Any,
    bin_res: Any,
    val_res: Any,
) -> dict[str, Any]:
    """Đóng gói kết quả từng bước chuyển đổi CFG -> CNF thành payload JSON."""

    # --- Chi tiết Bước 1: Loại bỏ ε-production ---
    eps_details: list[str] = []
    if eps_res.log.nullable_variables:
        eps_details.append(
            "Tập biến sinh được chuỗi rỗng (Nullable): {"
            + ", ".join(eps_res.log.nullable_variables)
            + "}."
        )
    else:
        eps_details.append("Không có biến nullable nào trong văn phạm.")

    if eps_res.log.fresh_start_created:
        eps_details.append(
            f"Tạo ký hiệu bắt đầu mới: {eps_res.log.new_start_symbol} → {eps_res.log.old_start_symbol}"
            + (f" ({eps_res.log.fresh_start_reason})." if eps_res.log.fresh_start_reason else ".")
        )
    if eps_res.log.preserves_epsilon:
        if eps_res.log.fresh_start_created:
            eps_details.append(
                f"Vì ε ∈ L(G), giữ lại luật {eps_res.log.new_start_symbol} → ε ở ký hiệu bắt đầu mới."
            )
        else:
            eps_details.append(
                f"Vì ε ∈ L(G) và {eps_res.log.new_start_symbol} không xuất hiện ở vế phải, "
                f"giữ nguyên luật {eps_res.log.new_start_symbol} → ε theo chuẩn Hopcroft."
            )

    eps_removed = [c.to_dict()["rule"].replace("->", "→") for c in eps_res.log.removed_rules]
    eps_added = [c.to_dict()["rule"].replace("->", "→") for c in eps_res.log.added_rules]
    if eps_removed:
        eps_details.append("Xóa luật rỗng: " + ", ".join(eps_removed) + ".")
    if eps_added:
        eps_details.append("Sinh thêm các luật thay thế: " + ", ".join(eps_added) + ".")
    if not eps_removed and not eps_added and not eps_res.log.fresh_start_created:
        if eps_res.log.preserves_epsilon:
            eps_details.append("Không có luật ε vi phạm CNF cần loại bỏ, giữ nguyên.")
        else:
            eps_details.append("Văn phạm không có luật ε cần loại bỏ, giữ nguyên.")

    # --- Chi tiết Bước 2: Loại bỏ luật sinh đơn vị ---
    unit_details: list[str] = []
    if unit_res.log.original_unit_rules:
        orig_units = [f"{r['lhs']} → {r['rhs']}" for r in unit_res.log.original_unit_rules]
        unit_details.append("Phát hiện các luật đơn vị: " + ", ".join(orig_units) + ".")

        non_trivial_closures = [
            f"UNIT({var}) = {{{', '.join(members)}}}"
            for var, members in unit_res.log.unit_closures.items()
            if len(members) > 1
        ]
        if non_trivial_closures:
            unit_details.append("Tính bao đóng đơn vị: " + "; ".join(non_trivial_closures) + ".")

        if unit_res.log.cycles:
            cycles_text = [" → ".join(c) for c in unit_res.log.cycles]
            unit_details.append("Phát hiện và xử lý chu trình đơn vị: " + "; ".join(cycles_text) + ".")

        added_unit_list: list[str] = []
        for lhs, rhs_list in sorted(unit_res.log.added_productions.items()):
            for rhs in rhs_list:
                rhs_str = " ".join(rhs) if rhs else "ε"
                added_unit_list.append(f"{lhs} → {rhs_str}")
        if added_unit_list:
            unit_details.append("Thêm các luật không đơn vị kế thừa: " + ", ".join(added_unit_list) + ".")
        unit_details.append("Xóa bỏ hoàn toàn các luật đơn vị ban đầu.")
    else:
        unit_details.append("Không có luật đơn vị A → B nào cần loại bỏ, giữ nguyên.")

    # --- Chi tiết Bước 3: Loại bỏ ký hiệu vô ích ---
    useless_details: list[str] = []
    useless_details.append(
        "Pha 1 (Biến sinh được chuỗi kết thúc - Generating): {"
        + ", ".join(useless_res.log.generating_variables)
        + "}."
    )
    if useless_res.log.non_generating_variables:
        useless_details.append(
            "Loại bỏ biến không sinh được: {"
            + ", ".join(useless_res.log.non_generating_variables)
            + "}."
        )
    useless_details.append(
        "Pha 2 (Biến đạt được từ ký hiệu bắt đầu - Reachable): {"
        + ", ".join(useless_res.log.reachable_variables)
        + "}."
    )
    if useless_res.log.unreachable_variables or useless_res.log.unreachable_terminals:
        removed_syms = (
            useless_res.log.unreachable_variables + useless_res.log.unreachable_terminals
        )
        useless_details.append("Loại bỏ ký hiệu không đạt được: {" + ", ".join(removed_syms) + "}.")
    useless_removed = [c.to_dict()["rule"].replace("->", "→") for c in useless_res.log.removed_rules]
    if useless_removed:
        useless_details.append("Các luật bị xóa: " + ", ".join(useless_removed) + ".")
    else:
        useless_details.append("Tất cả biến và ký hiệu kết thúc đều có ích, không có luật nào bị xóa.")

    # --- Chi tiết Bước 4: Thay thế Terminal trong luật dài ---
    term_details: list[str] = []
    if term_res.terminal_map:
        mappings = [
            f"Đặt {var} → {term} (thay cho terminal '{term}')"
            for term, var in sorted(term_res.terminal_map.items())
        ]
        term_details.append("Đặt biến trung gian cho các terminal trong luật dài:")
        for m in mappings:
            term_details.append(m)

        replacements = [
            s.replace("->", "→").replace("==>", "⇒")
            for s in term_res.log.steps
            if s.startswith("Thay thế:")
        ]
        if replacements:
            term_details.append("Biến đổi các luật sinh chứa terminal:")
            for r in replacements:
                term_details.append(r)
    else:
        term_details.append("Không có luật dài (≥ 2 ký hiệu) nào chứa terminal cần thay thế.")

    # --- Chi tiết Bước 5: Nhị phân hóa (Binarization) ---
    bin_details: list[str] = []
    if bin_res.log.new_variables:
        bin_details.append(
            "Đặt thêm các biến trung gian nhị phân: {"
            + ", ".join(bin_res.log.new_variables)
            + "}."
        )
        for s in bin_res.log.steps:
            if s.startswith("Nhị phân hóa:"):
                bin_details.append(s.replace("->", "→").replace("==>", "⇒"))
    else:
        bin_details.append("Mọi luật sinh đều đã có độ dài ≤ 2 ký hiệu, không cần nhị phân hóa thêm.")

    return {
        "cnf_grammar": bin_res.grammar.to_dict(),
        "cnf_formatted_rules": _format_grammar_rules(bin_res.grammar),
        "cnf_production_count": bin_res.grammar.production_count(),
        "is_cnf": val_res.is_cnf,
        "validation": val_res.to_dict(),
        "steps": [
            {
                "id": "remove_epsilon",
                "title": "Bước 1: Loại bỏ luật sinh rỗng (ε-production)",
                "rule_count_before": eps_res.log.rule_count_before,
                "rule_count_after": eps_res.log.rule_count_after,
                "changed": bool(eps_removed or eps_added or eps_res.log.fresh_start_created),
                "details": eps_details,
                "formatted_rules": _format_grammar_rules(eps_res.grammar),
                "log": eps_res.log.to_dict(),
            },
            {
                "id": "remove_unit",
                "title": "Bước 2: Loại bỏ luật sinh đơn vị (Unit production)",
                "rule_count_before": unit_res.log.initial_production_count,
                "rule_count_after": unit_res.log.final_production_count,
                "changed": bool(unit_res.log.original_unit_rules),
                "details": unit_details,
                "formatted_rules": _format_grammar_rules(unit_res.grammar),
                "log": unit_res.log.to_dict(),
            },
            {
                "id": "remove_useless",
                "title": "Bước 3: Loại bỏ ký hiệu vô ích (Useless symbols)",
                "rule_count_before": useless_res.log.rule_count_before,
                "rule_count_after": useless_res.log.rule_count_after,
                "changed": bool(
                    useless_res.log.removed_rules
                    or useless_res.log.removed_variables
                    or useless_res.log.removed_terminals
                ),
                "details": useless_details,
                "formatted_rules": _format_grammar_rules(useless_res.grammar),
                "log": useless_res.log.to_dict(),
            },
            {
                "id": "replace_terminals",
                "title": "Bước 4: Đặt biến trung gian thay Terminal trong luật dài",
                "rule_count_before": term_res.log.rule_count_before,
                "rule_count_after": term_res.log.rule_count_after,
                "changed": bool(term_res.terminal_map),
                "details": term_details,
                "formatted_rules": _format_grammar_rules(term_res.grammar),
                "log": term_res.log.to_dict(),
            },
            {
                "id": "binarize",
                "title": "Bước 5: Nhị phân hóa luật dài hơn 2 ký hiệu (Binarization)",
                "rule_count_before": bin_res.log.rule_count_before,
                "rule_count_after": bin_res.log.rule_count_after,
                "changed": bool(bin_res.log.new_variables),
                "details": bin_details,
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
    """Phân tích cú pháp văn phạm CFG và trả về giải thích hoặc lỗi chi tiết theo từng dòng."""
    try:
        if not request.is_json:
            return _json_error(
                400,
                "INVALID_JSON",
                "Yêu cầu phải có định dạng JSON (Content-Type: application/json).",
                "Gửi payload JSON hợp lệ chứa trường 'grammar'.",
            )

        grammar_text, start_symbol, word_raw = _extract_payload()
        limit_error = _check_payload_limits(grammar_text, word_raw)
        if limit_error is not None:
            return limit_error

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
                "analysis": _build_parse_analysis(parsed.grammar),
                "word": word_raw.strip(),
                "word_tokens": word_tokens,
                "unknown_word_tokens": unknown_tokens,
            }
        )
    except APIInputError as error:
        return _json_error(error.status, error.code, str(error), error.suggestion)
    except Exception:
        current_app.logger.exception("Không thể phân tích CFG")
        return _json_error(
            500,
            "INTERNAL_ERROR",
            "Đã xảy ra lỗi nội bộ khi phân tích văn phạm.",
            "Kiểm tra lại dữ liệu đầu vào hoặc thử lại sau.",
        )


@main_bp.post("/api/cnf")
def api_cnf():
    """Phân tích CFG và chuyển đổi hoàn chỉnh sang dạng chuẩn Chomsky (CNF)."""
    try:
        if not request.is_json:
            return _json_error(
                400,
                "INVALID_JSON",
                "Yêu cầu phải có định dạng JSON (Content-Type: application/json).",
                "Gửi payload JSON hợp lệ chứa trường 'grammar'.",
            )

        grammar_text, start_symbol, word_raw = _extract_payload()
        limit_error = _check_payload_limits(grammar_text, word_raw)
        if limit_error is not None:
            return limit_error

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
                "analysis": _build_parse_analysis(
                    parsed.grammar, include_cnf_suggestion=False
                ),
                "word": word_raw.strip(),
                "word_tokens": word_tokens,
                "unknown_word_tokens": unknown_tokens,
                **cnf_data,
            }
        )
    except APIInputError as error:
        return _json_error(error.status, error.code, str(error), error.suggestion)
    except Exception:
        current_app.logger.exception("Không thể chuyển CFG sang CNF")
        return _json_error(
            500,
            "INTERNAL_ERROR",
            "Đã xảy ra lỗi nội bộ khi chuyển đổi sang CNF.",
            "Kiểm tra lại dữ liệu đầu vào hoặc thử lại sau.",
        )


def _cyk_json_error(
    status_code: int,
    code: str,
    message: str,
    suggestion: str = "",
    start_symbol: str = "S",
):
    """Trả về lỗi JSON cho /api/cyk kèm đầy đủ explanation và complexity."""
    errors = [
        {
            "line": 0,
            "column": 0,
            "code": code,
            "content": "",
            "message": message,
            "suggestion": suggestion,
        }
    ]
    err_explanation = explain_cyk_input_error(errors, start_symbol=start_symbol)
    return (
        jsonify(
            {
                "success": False,
                "errors": errors,
                "grammar": None,
                "explanation": err_explanation.to_dict(),
                "complexity": err_explanation.complexity.to_dict(),
                "parse_tree": None,
            }
        ),
        status_code,
    )


@main_bp.post("/api/cyk")
def api_cyk():
    """Chuyển đổi CNF, chạy CYK và trả về dữ liệu giải thích + độ phức tạp (T17)."""
    try:
        if not request.is_json:
            return _cyk_json_error(
                400,
                "INVALID_JSON",
                "Yêu cầu phải có định dạng JSON (Content-Type: application/json).",
                "Gửi payload JSON hợp lệ chứa trường 'grammar' và 'word'.",
            )

        grammar_text, start_symbol, word_raw = _extract_payload()
        if len(grammar_text) > MAX_GRAMMAR_LENGTH:
            return _cyk_json_error(
                413,
                "PAYLOAD_TOO_LARGE",
                f"Văn phạm CFG vượt quá giới hạn cho phép ({MAX_GRAMMAR_LENGTH:,} ký tự).",
                "Rút gọn văn phạm trước khi gửi lại.",
                start_symbol=start_symbol or "S",
            )
        if len(word_raw) > MAX_WORD_LENGTH:
            return _cyk_json_error(
                413,
                "PAYLOAD_TOO_LARGE",
                f"Chuỗi kiểm tra vượt quá giới hạn cho phép ({MAX_WORD_LENGTH:,} ký tự).",
                "Rút gọn chuỗi kiểm tra trước khi gửi lại.",
                start_symbol=start_symbol or "S",
            )

        parsed = parseGrammar(grammar_text, start_symbol=start_symbol)
        if not parsed.success or parsed.grammar is None:
            error_dicts = [err.to_dict() for err in parsed.errors]
            err_explanation = explain_cyk_input_error(
                error_dicts,
                start_symbol=start_symbol or "S",
            )
            return (
                jsonify(
                    {
                        "success": False,
                        "errors": error_dicts,
                        "grammar": None,
                        "explanation": err_explanation.to_dict(),
                        "complexity": err_explanation.complexity.to_dict(),
                        "parse_tree": None,
                    }
                ),
                400,
            )

        if not word_raw.strip():
            empty_word_errors = [
                {
                    "line": 0,
                    "column": 0,
                    "code": "EMPTY_WORD",
                    "content": "",
                    "message": "Vui lòng nhập chuỗi cần kiểm tra (hoặc nhập ε cho chuỗi rỗng).",
                    "suggestion": "Nhập chuỗi terminal thuộc Σ, ví dụ: baaba hoặc ε.",
                }
            ]
            err_explanation = explain_cyk_input_error(
                empty_word_errors,
                start_symbol=parsed.grammar.start_symbol,
            )
            return (
                jsonify(
                    {
                        "success": False,
                        "errors": empty_word_errors,
                        "grammar": parsed.grammar.to_dict(),
                        "explanation": err_explanation.to_dict(),
                        "complexity": err_explanation.complexity.to_dict(),
                        "parse_tree": None,
                    }
                ),
                400,
            )

        word_tokens = tokenize_word(word_raw, terminals=parsed.grammar.terminals)
        unknown_tokens = [
            tok for tok in word_tokens if tok not in parsed.grammar.terminals
        ]
        if len(word_tokens) > MAX_CYK_TOKENS:
            raise APIInputError(
                "PROCESSING_LIMIT_EXCEEDED",
                f"Chuỗi có {len(word_tokens)} token, vượt giới hạn trình diễn {MAX_CYK_TOKENS} token.",
                "Rút gọn chuỗi; mỗi ký hiệu như id được tính là một token.", 413,
            )
        cnf_grammar, cnf_data = _run_cnf_pipeline_with_grammar(parsed.grammar)
        if not cnf_data["is_cnf"]:
            current_app.logger.error("Validator từ chối kết quả pipeline CNF")
            return _cyk_json_error(
                500, "CNF_VALIDATION_FAILED",
                "Không thể chạy CYK vì kết quả chuyển đổi chưa đạt chuẩn CNF.",
                "Thử một văn phạm nhỏ hơn và báo lại dữ liệu gây lỗi.",
                start_symbol=cnf_grammar.start_symbol,
            )
        if len(word_tokens) ** 3 * max(1, cnf_grammar.production_count()) > MAX_CYK_WORK:
            raise APIInputError(
                "PROCESSING_LIMIT_EXCEEDED",
                "Tổ hợp độ dài chuỗi và số luật vượt ngân sách trình diễn.",
                "Giảm số token hoặc số luật sinh rồi chạy lại.", 413,
            )
        cyk_result = run_cyk(cnf_grammar, word_tokens)
        explanation = explain_cyk(cyk_result, cnf_grammar)
        parse_tree = build_parse_tree(cyk_result)

        ready_for_cyk = len(unknown_tokens) == 0 and cnf_data["is_cnf"]
        if unknown_tokens:
            cyk_message = (
                "Cảnh báo: Chuỗi chứa ký hiệu chưa thuộc tập kết thúc Σ "
                f"({', '.join(unknown_tokens)}). {explanation.summary}"
            )
        else:
            cyk_message = explanation.summary

        return jsonify(
            {
                "success": True,
                "errors": [],
                "grammar": parsed.grammar.to_dict(),
                "production_count": parsed.grammar.production_count(),
                "formatted_rules": _format_grammar_rules(parsed.grammar),
                "analysis": _build_parse_analysis(
                    parsed.grammar, include_cnf_suggestion=False
                ),
                "word": word_raw.strip(),
                "word_tokens": word_tokens,
                "unknown_word_tokens": unknown_tokens,
                "ready_for_cyk": ready_for_cyk,
                "cyk_implemented": True,
                "accepted": cyk_result.accepted,
                "membership": cyk_result.membership,
                "cyk": cyk_result.to_dict(),
                "parse_tree": parse_tree.to_dict() if parse_tree is not None else None,
                "explanation": explanation.to_dict(),
                "complexity": explanation.complexity.to_dict(),
                "cyk_message": cyk_message,
                **cnf_data,
            }
        )
    except APIInputError as error:
        return _cyk_json_error(error.status, error.code, str(error), error.suggestion)
    except Exception:
        current_app.logger.exception("Không thể hoàn thành pipeline CYK")
        return _cyk_json_error(
            500,
            "INTERNAL_ERROR",
            "Đã xảy ra lỗi nội bộ khi chuẩn bị dữ liệu CYK.",
            "Kiểm tra lại dữ liệu đầu vào hoặc thử lại sau.",
        )
