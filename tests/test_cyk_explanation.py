"""Bộ kiểm thử đơn vị và API contract cho T17 (CYK Explanation & Complexity)."""

import json

import pytest
from flask import Flask
from flask.testing import FlaskClient

from app import create_app
from app.algorithms.cyk import (
    CYKComplexityStats,
    CYKExplanation,
    compute_cyk_complexity,
    explainCYK,
    explain_cyk,
    explain_cyk_input_error,
    run_cyk,
    run_cyk_word,
)
from app.models.grammar import EPSILON, Grammar


def _classic_cnf_grammar() -> Grammar:
    """Văn phạm CNF kinh điển: S -> AB | BC, A -> BA | a, B -> CC | b, C -> AB | a."""
    g = Grammar(variables={"S", "A", "B", "C"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("A", "B"))
    g.add_production("S", ("B", "C"))
    g.add_production("A", ("B", "A"))
    g.add_production("A", ("a",))
    g.add_production("B", ("C", "C"))
    g.add_production("B", ("b",))
    g.add_production("C", ("A", "B"))
    g.add_production("C", ("a",))
    return g


def _ambiguous_cnf_grammar() -> Grammar:
    """Văn phạm CNF mơ hồ: S -> S S | a (chuỗi 'aaa' có 2 cây dẫn xuất khác nhau)."""
    g = Grammar(variables={"S"}, terminals={"a"}, start_symbol="S")
    g.add_production("S", ("S", "S"))
    g.add_production("S", ("a",))
    return g


@pytest.fixture()
def app() -> Flask:
    return create_app({"TESTING": True, "SECRET_KEY": "test-t17-key"})


@pytest.fixture()
def client(app: Flask) -> FlaskClient:
    return app.test_client()


def test_explain_cyk_short_string_accepted_and_rejected() -> None:
    """Chuỗi ngắn độ dài n = 1: Accepted qua luật terminal và Rejected khi thiếu start symbol."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("a",))
    g.add_production("A", ("b",))

    acc_res = run_cyk(g, ["a"])
    acc_exp = explain_cyk(acc_res, g)

    assert isinstance(acc_exp, CYKExplanation)
    assert acc_exp.accepted is True
    assert acc_exp.membership == "Accepted"
    assert acc_exp.is_ambiguous is False
    assert len(acc_exp.primary_splits) == 1
    assert acc_exp.primary_splits[0].source == "terminal"
    assert acc_exp.primary_splits[0].rule == "S -> a"
    assert acc_exp.rejection_reasons == ()
    assert acc_exp.complexity.n == 1
    assert acc_exp.complexity.table_cells == 1
    assert acc_exp.complexity.split_evaluations == 0

    rej_res = run_cyk(g, ["b"])
    rej_exp = explain_cyk(rej_res, g)

    assert rej_exp.accepted is False
    assert rej_exp.membership == "Rejected"
    assert rej_exp.top_cell_variables == ("A",)
    reason_codes = {r.code for r in rej_exp.rejection_reasons}
    assert "START_SYMBOL_MISSING" in reason_codes


def test_explain_cyk_empty_string_accepted_and_rejected() -> None:
    """Chuỗi rỗng ε (n = 0): Accepted khi có S -> ε, Rejected khi không có."""
    g_eps = Grammar(variables={"S"}, terminals={"a"}, start_symbol="S")
    g_eps.add_production("S", EPSILON)
    g_eps.add_production("S", ("a",))

    acc_exp = explain_cyk(run_cyk(g_eps, []), g_eps)
    assert acc_exp.accepted is True
    assert acc_exp.complexity.n == 0
    assert acc_exp.complexity.table_cells == 0
    assert acc_exp.complexity.estimated_operations == 0
    assert acc_exp.primary_splits[0].source == "epsilon"
    assert acc_exp.primary_splits[0].rule == "S -> ε"

    g_no_eps = Grammar(variables={"S"}, terminals={"a"}, start_symbol="S")
    g_no_eps.add_production("S", ("a",))

    rej_exp = explain_cyk(run_cyk(g_no_eps, []), g_no_eps)
    assert rej_exp.accepted is False
    assert rej_exp.complexity.estimated_operations == 0
    assert rej_exp.rejection_reasons[0].code == "EMPTY_STRING_NOT_ACCEPTED"


def test_explain_cyk_classic_accepted_key_splits_and_complexity() -> None:
    """Chuỗi 'baaba' trên văn phạm kinh điển: trả luật/split chính và thống kê chính xác."""
    g = _classic_cnf_grammar()
    cyk_res = run_cyk_word(g, "baaba")
    exp = explainCYK(cyk_res, g)

    assert exp.accepted is True
    assert exp.membership == "Accepted"
    assert exp.tokens == ("b", "a", "a", "b", "a")
    assert "S" in exp.top_cell_variables
    assert len(exp.primary_splits) >= 1

    first = exp.primary_splits[0]
    assert first.variable == "S"
    assert first.source == "binary"
    assert first.split is not None
    assert 1 <= first.split < 5
    assert first.left_cell == (0, first.split)
    assert first.right_cell == (first.split, 5 - first.split)
    assert first.left_substring + first.right_substring == exp.tokens

    stats = exp.complexity
    assert isinstance(stats, CYKComplexityStats)
    assert stats.n == 5
    assert stats.production_count == 8
    assert stats.table_cells == 15
    assert stats.split_evaluations == 20
    assert stats.combination_checks > 0
    assert stats.estimated_operations == (5 ** 3) * 8
    assert stats.theoretical_time == "O(n^3 * |P|)"
    assert stats.theoretical_space == "O(n^2 * |V|)"


def test_explain_cyk_long_string_complexity_formulas() -> None:
    """Chuỗi dài (n = 12): kiểm chứng công thức số ô, điểm chia và số phép kết hợp."""
    g = _ambiguous_cnf_grammar()
    tokens = ["a"] * 12
    cyk_res = run_cyk(g, tokens)
    exp = explain_cyk(cyk_res, g)

    assert exp.accepted is True
    stats = exp.complexity
    assert stats.n == 12
    assert stats.table_cells == 12 * 13 // 2  # 78
    assert stats.non_empty_cells == 78
    assert stats.split_evaluations == 12 * (144 - 1) // 6  # 286
    assert stats.combination_checks == 286  # mỗi ô đều có đúng 1 biến {S}
    assert stats.estimated_operations == (12 ** 3) * 2


def test_explain_cyk_ambiguous_grammar_detection() -> None:
    """Grammar mơ hồ (S -> S S | a với 'aaa'): nhận diện is_ambiguous=True và >= 2 splits."""
    g = _ambiguous_cnf_grammar()
    cyk_res = run_cyk_word(g, "aaa")
    exp = explain_cyk(cyk_res, g)

    assert exp.accepted is True
    assert exp.is_ambiguous is True
    assert exp.root_derivation_count == 2
    assert exp.total_derivation_count == 2
    assert len(exp.primary_splits) == 2
    splits = {item.split for item in exp.primary_splits}
    assert splits == {1, 2}


def test_explain_cyk_ambiguity_only_in_child_subtree() -> None:
    """Mơ hồ chỉ nằm ở nhánh con: ô gốc có 1 trace, nhánh con có 2 cách sinh."""
    g = Grammar(variables={"S", "A", "B"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("A", "B"))
    g.add_production("A", ("A", "A"))
    g.add_production("A", ("a",))
    g.add_production("B", ("b",))

    cyk_res = run_cyk_word(g, "aaab")
    exp = explain_cyk(cyk_res, g)

    assert exp.accepted is True
    assert exp.is_ambiguous is True
    assert exp.root_derivation_count == 1
    assert exp.total_derivation_count == 2
    assert "ở nhánh con" in exp.summary
    assert "tổng 2 cây dẫn xuất" in exp.summary


def test_explain_cyk_unknown_terminal_and_no_producer() -> None:
    """Terminal lạ ngoài Σ và terminal trong Σ nhưng không có luật sinh A -> a."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("A", "A"))
    g.add_production("A", ("a",))

    # 'x' không thuộc Σ, 'b' thuộc Σ nhưng không có luật sinh ra 'b'
    cyk_res = run_cyk(g, ["a", "x", "b"])
    exp = explain_cyk(cyk_res, g)

    assert exp.accepted is False
    codes = {r.code for r in exp.rejection_reasons}
    assert "UNKNOWN_TERMINAL" in codes
    assert "NO_TERMINAL_PRODUCER" in codes
    assert "EMPTY_BASE_CELL" in codes


def test_explain_cyk_rejected_no_valid_combination() -> None:
    """Hàng cơ sở đều khác rỗng nhưng không ghép được lên ô đích T[0, n]."""
    g = Grammar(variables={"S", "A", "B"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("A", "B"))
    g.add_production("A", ("a",))
    g.add_production("B", ("b",))

    # Chuỗi 'ba' có ô cơ sở T[0,1]={B}, T[1,1]={A}, nhưng không có luật tạo (B, A)
    cyk_res = run_cyk(g, ["b", "a"])
    exp = explain_cyk(cyk_res, g)

    assert exp.accepted is False
    assert exp.top_cell_variables == ()
    codes = {r.code for r in exp.rejection_reasons}
    assert "NO_VALID_COMBINATION" in codes
    assert "EMPTY_BASE_CELL" not in codes


def test_explain_cyk_input_error_model_and_type_validation() -> None:
    """Kiểm tra explain_cyk_input_error, truyền input_errors và kiểm tra kiểu TypeError."""
    err_exp = explain_cyk_input_error(
        [{"line": 1, "column": 1, "code": "MISSING_ARROW", "message": "Thiếu mũi tên"}],
        start_symbol="S",
        tokens=("a", "b"),
    )
    assert err_exp.accepted is False
    assert err_exp.rejection_reasons[0].code == "INPUT_ERROR"
    assert len(err_exp.input_errors) == 1
    assert isinstance(json.dumps(err_exp.to_dict(), ensure_ascii=False), str)

    g = _classic_cnf_grammar()
    cyk_res = run_cyk_word(g, "a")
    with pytest.raises(TypeError):
        explain_cyk("not-a-result", g)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        explain_cyk(cyk_res, "not-a-grammar")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        compute_cyk_complexity("not-a-result", g)  # type: ignore[arg-type]


def test_api_cyk_contract_accepted_rejected_ambiguous_and_errors(
    client: FlaskClient,
) -> None:
    """Kiểm tra JSON API contract của POST /api/cyk để TV4 dùng ở T19."""
    # 1. Accepted (classic CNF)
    r_acc = client.post(
        "/api/cyk",
        json={
            "grammar": "S -> AB | BC\nA -> BA | a\nB -> CC | b\nC -> AB | a",
            "start_symbol": "S",
            "word": "baaba",
        },
    )
    d_acc = r_acc.get_json()
    assert r_acc.status_code == 200
    assert d_acc["cyk_implemented"] is True
    assert d_acc["accepted"] is True
    assert d_acc["membership"] == "Accepted"
    assert d_acc["explanation"]["accepted"] is True
    assert len(d_acc["explanation"]["primary_splits"]) >= 1
    assert d_acc["complexity"]["n"] == 5
    assert d_acc["complexity"]["table_cells"] == 15

    # 2. Rejected (không thuộc ngôn ngữ)
    r_rej = client.post(
        "/api/cyk",
        json={
            "grammar": "S -> A B\nA -> a\nB -> b",
            "start_symbol": "S",
            "word": "ba",
        },
    )
    d_rej = r_rej.get_json()
    assert r_rej.status_code == 200
    assert d_rej["accepted"] is False
    assert d_rej["membership"] == "Rejected"
    assert len(d_rej["explanation"]["rejection_reasons"]) >= 1

    # 3. Ambiguous grammar
    r_amb = client.post(
        "/api/cyk",
        json={
            "grammar": "S -> S S | a",
            "start_symbol": "S",
            "word": "aaa",
        },
    )
    d_amb = r_amb.get_json()
    assert r_amb.status_code == 200
    assert d_amb["accepted"] is True
    assert d_amb["explanation"]["is_ambiguous"] is True
    assert d_amb["explanation"]["root_derivation_count"] == 2

    # 4. Input error returns explanation model in 400 JSON
    r_err = client.post(
        "/api/cyk",
        json={"grammar": "S a b", "start_symbol": "S", "word": "ab"},
    )
    d_err = r_err.get_json()
    assert r_err.status_code == 400
    assert d_err["success"] is False
    assert d_err["explanation"]["rejection_reasons"][0]["code"] == "INPUT_ERROR"

    # 5. Non-JSON payload and oversized payload also return explanation & complexity
    r_non_json = client.post("/api/cyk", data="S -> a", content_type="text/plain")
    d_non_json = r_non_json.get_json()
    assert r_non_json.status_code == 400
    assert d_non_json["errors"][0]["code"] == "INVALID_JSON"
    assert d_non_json["explanation"]["rejection_reasons"][0]["code"] == "INPUT_ERROR"
    assert d_non_json["complexity"]["n"] == 0

    r_large = client.post(
        "/api/cyk",
        json={"grammar": "S -> a", "start_symbol": "S", "word": "a" * 10_001},
    )
    d_large = r_large.get_json()
    assert r_large.status_code == 413
    assert d_large["errors"][0]["code"] == "PAYLOAD_TOO_LARGE"
    assert d_large["explanation"]["rejection_reasons"][0]["code"] == "INPUT_ERROR"
    assert d_large["complexity"]["n"] == 0
