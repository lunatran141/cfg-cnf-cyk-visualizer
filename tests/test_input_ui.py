"""Bộ kiểm thử cho T10 — Input Panel UI và API kết nối Parser/CNF/CYK."""

import pytest
from flask import Flask
from flask.testing import FlaskClient

from app import create_app


@pytest.fixture()
def app() -> Flask:
    return create_app({"TESTING": True, "SECRET_KEY": "test-t10-key"})


@pytest.fixture()
def client(app: Flask) -> FlaskClient:
    return app.test_client()


def test_home_page_contains_input_panel_elements(client: FlaskClient) -> None:
    """Trang chủ phải hiển thị đầy đủ thành phần của Input Panel T10."""
    response = client.get("/")
    html = response.data.decode("utf-8")

    assert response.status_code == 200
    assert 'id="example-select"' in html
    assert 'id="load-example-button"' in html
    assert 'id="line-numbers"' in html
    assert 'id="grammar-input"' in html
    assert 'id="parse-button"' in html
    assert 'id="cnf-button"' in html
    assert 'id="cyk-button"' in html
    assert 'id="error-panel"' in html
    assert "Hướng dẫn cú pháp CFG nhanh" in html


def test_api_parse_valid_grammar(client: FlaskClient) -> None:
    """POST /api/parse trả về grammar đã parse và danh sách token của chuỗi."""
    response = client.post(
        "/api/parse",
        json={
            "grammar": "S -> AB | BC\nA -> BA | a\nB -> CC | b\nC -> AB | a",
            "start_symbol": "S",
            "word": "baaba",
        },
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["success"] is True
    assert data["errors"] == []
    assert data["grammar"]["start_symbol"] == "S"
    assert data["production_count"] == 8
    assert data["word_tokens"] == ["b", "a", "a", "b", "a"]
    assert data["unknown_word_tokens"] == []
    assert data["analysis"]["is_already_cnf"] is True
    assert len(data["analysis"]["notes"]) >= 2


def test_api_parse_multiline_errors_with_line_numbers(client: FlaskClient) -> None:
    """POST /api/parse trả về lỗi đúng số dòng khi văn phạm có nhiều lỗi cú pháp."""
    bad_grammar = "\n".join(
        [
            "S -> A B",
            "A a | b",
            "b -> c",
            "C -> a | ",
            "D -> ε a",
        ]
    )
    response = client.post(
        "/api/parse",
        json={"grammar": bad_grammar, "start_symbol": "S", "word": "ab"},
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert data["grammar"] is None
    assert len(data["errors"]) >= 4

    error_lines = {err["line"] for err in data["errors"]}
    assert {2, 3, 4, 5}.issubset(error_lines)
    for err in data["errors"]:
        assert err["code"]
        assert err["message"]
        assert err["suggestion"]


def test_api_parse_empty_grammar(client: FlaskClient) -> None:
    """POST /api/parse với văn phạm rỗng phải báo lỗi 400."""
    response = client.post(
        "/api/parse",
        json={"grammar": "   \n  ", "start_symbol": "S", "word": "a"},
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert len(data["errors"]) >= 1


def test_api_parse_operator_grammar_and_unknown_word_token(client: FlaskClient) -> None:
    """Hỗ trợ văn phạm biểu thức (+, *, id) và cảnh báo terminal lạ trong chuỗi."""
    response = client.post(
        "/api/parse",
        json={
            "grammar": "E -> E + T | T\nT -> T * id | id",
            "start_symbol": "E",
            "word": "id + id * x",
        },
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["success"] is True
    assert data["word_tokens"] == ["id", "+", "id", "*", "x"]
    assert data["unknown_word_tokens"] == ["x"]


def test_api_parse_long_input_grammar(client: FlaskClient) -> None:
    """Kiểm tra hoạt động ổn định với văn phạm có nhiều dòng (input dài)."""
    lines = ["S -> A1"]
    for i in range(1, 35):
        lines.append(f"A{i} -> a A{i + 1} | a")
    lines.append("A35 -> b")

    response = client.post(
        "/api/parse",
        json={"grammar": "\n".join(lines), "start_symbol": "S", "word": "aaab"},
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["success"] is True
    assert len(data["grammar"]["variables"]) == 36


def test_api_cnf_converts_general_cfg_and_validates(client: FlaskClient) -> None:
    """POST /api/cnf chạy đủ 5 bước chuyển đổi và đạt validateCNF."""
    response = client.post(
        "/api/cnf",
        json={
            "grammar": "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c",
            "start_symbol": "S",
            "word": "aab",
        },
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["success"] is True
    assert data["is_cnf"] is True
    assert len(data["steps"]) == 5
    assert data["cnf_production_count"] > 0

    # Không hiển thị mã task nội bộ (T04, T06, T07, T08) trên tiêu đề bước UI
    # và không tự thêm dấu chấm đầu dòng "• " vào danh sách details
    for step in data["steps"]:
        for code in ("T04", "T06", "T07", "T08"):
            assert code not in step["title"]
        assert isinstance(step["details"], list)
        assert len(step["details"]) >= 1
        assert all(not line.startswith("•") for line in step["details"])

    # Khi đã ở kết quả /api/cnf, không lặp lời khuyên bấm lại "Chuyển sang CNF"
    assert all("Chuyển sang CNF" not in note for note in data["analysis"]["notes"])

    # Bước 4 phải nêu rõ biến trung gian đặt cho terminal; Bước 5 nêu rõ biến nhị phân
    step4 = next(s for s in data["steps"] if s["id"] == "replace_terminals")
    step5 = next(s for s in data["steps"] if s["id"] == "binarize")
    assert any("Đặt " in line for line in step4["details"])
    assert any("biến trung gian nhị phân" in line for line in step5["details"])


def test_api_parse_non_cnf_keeps_cnf_suggestion(client: FlaskClient) -> None:
    """POST /api/parse với CFG chưa đạt CNF vẫn gợi ý người dùng chuyển sang CNF."""
    response = client.post(
        "/api/parse",
        json={"grammar": "S -> a A b | ε\nA -> a", "start_symbol": "S", "word": "aab"},
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["analysis"]["is_already_cnf"] is False
    # S không xuất hiện ở vế phải nên S -> ε hợp lệ theo Hopcroft, không bị liệt kê là luật ε lỗi.
    assert data["analysis"]["epsilon_rules"] == []
    assert any("Chuyển sang CNF" in note for note in data["analysis"]["notes"])


def test_api_cnf_hopcroft_fresh_start_cases(client: FlaskClient) -> None:
    """API /api/cnf chỉ sinh S0 khi S vừa sinh ε vừa xuất hiện ở vế phải."""
    # TH1: S ở vế phải nhưng không sinh ε -> giữ nguyên S (5 luật CNF gọn)
    res_no_eps = client.post(
        "/api/cnf",
        json={"grammar": "S -> a S b | a b", "start_symbol": "S", "word": "aabb"},
    )
    d1 = res_no_eps.get_json()
    assert res_no_eps.status_code == 200
    assert d1["is_cnf"] is True
    assert d1["cnf_grammar"]["start_symbol"] == "S"
    assert d1["cnf_production_count"] == 5

    # TH2: S sinh ε nhưng không ở vế phải -> giữ nguyên S -> ε, không tạo S0
    res_eps_only = client.post(
        "/api/cnf",
        json={"grammar": "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c", "start_symbol": "S", "word": "aab"},
    )
    d2 = res_eps_only.get_json()
    assert res_eps_only.status_code == 200
    assert d2["is_cnf"] is True
    assert d2["cnf_grammar"]["start_symbol"] == "S"
    step1_details = next(s for s in d2["steps"] if s["id"] == "remove_epsilon")["details"]
    assert all("bắt đầu mới" not in line for line in step1_details)

    # TH3: S vừa sinh ε vừa ở vế phải -> bắt buộc tạo S0
    res_both = client.post(
        "/api/cnf",
        json={"grammar": "S -> a S b | ε", "start_symbol": "S", "word": "aabb"},
    )
    d3 = res_both.get_json()
    assert res_both.status_code == 200
    assert d3["is_cnf"] is True
    assert d3["cnf_grammar"]["start_symbol"] == "S0"


def test_api_cnf_rejects_invalid_grammar(client: FlaskClient) -> None:
    """POST /api/cnf trả 400 kèm lỗi theo dòng khi CFG không hợp lệ."""
    response = client.post(
        "/api/cnf",
        json={"grammar": "S A B", "start_symbol": "S", "word": "a"},
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert data["errors"][0]["line"] == 1


def test_api_cyk_requires_word(client: FlaskClient) -> None:
    """POST /api/cyk yêu cầu bắt buộc nhập chuỗi (hoặc ε)."""
    response = client.post(
        "/api/cyk",
        json={"grammar": "S -> a", "start_symbol": "S", "word": "   "},
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert data["errors"][0]["code"] == "EMPTY_WORD"


def test_api_cyk_accepts_valid_word_and_epsilon(client: FlaskClient) -> None:
    """POST /api/cyk chuẩn hóa CNF sẵn sàng và hỗ trợ cả chuỗi rỗng ε."""
    res1 = client.post(
        "/api/cyk",
        json={"grammar": "S -> a S b | ε", "start_symbol": "S", "word": "ε"},
    )
    d1 = res1.get_json()
    assert res1.status_code == 200
    assert d1["success"] is True
    assert d1["is_cnf"] is True
    assert d1["word_tokens"] == []
    for code in ("T10", "T14"):
        assert code not in d1["cyk_message"]

    # Thao tác lặp lại nhiều lần không bị ảnh hưởng trạng thái
    res2 = client.post(
        "/api/cyk",
        json={"grammar": "S -> a S b | a b", "start_symbol": "S", "word": "aabb"},
    )
    d2 = res2.get_json()
    assert res2.status_code == 200
    assert d2["success"] is True
    assert d2["is_cnf"] is True
    assert d2["ready_for_cyk"] is True
    assert d2["word_tokens"] == ["a", "a", "b", "b"]
    for code in ("T10", "T14"):
        assert code not in d2["cyk_message"]
    assert all("Chuyển sang CNF" not in note for note in d2["analysis"]["notes"])


def test_api_parse_invalid_start_symbol(client: FlaskClient) -> None:
    """POST /api/parse báo lỗi 400 khi start_symbol không tồn tại trong văn phạm."""
    response = client.post(
        "/api/parse",
        json={"grammar": "S -> a", "start_symbol": "Z", "word": "a"},
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert len(data["errors"]) >= 1


def test_api_parse_non_json_payload(client: FlaskClient) -> None:
    """Gửi payload không phải JSON phải trả về HTTP 400 dạng JSON (INVALID_JSON)."""
    response = client.post(
        "/api/parse",
        data="S -> a",
        content_type="text/plain",
    )
    data = response.get_json()

    assert response.status_code == 400
    assert data["success"] is False
    assert data["errors"][0]["code"] == "INVALID_JSON"


def test_api_rejects_oversized_payload(client: FlaskClient) -> None:
    """Gửi văn phạm hoặc chuỗi vượt giới hạn kích thước trả về HTTP 413 dạng JSON."""
    huge_grammar = "S -> a\n" * 20_000
    res1 = client.post(
        "/api/parse",
        json={"grammar": huge_grammar, "start_symbol": "S", "word": "a"},
    )
    d1 = res1.get_json()
    assert res1.status_code == 413
    assert d1["success"] is False
    assert d1["errors"][0]["code"] == "PAYLOAD_TOO_LARGE"

    res2 = client.post(
        "/api/cyk",
        json={"grammar": "S -> a", "start_symbol": "S", "word": "a" * 10_001},
    )
    d2 = res2.get_json()
    assert res2.status_code == 413
    assert d2["success"] is False
    assert d2["errors"][0]["code"] == "PAYLOAD_TOO_LARGE"


def test_api_cyk_unknown_terminal_warns(client: FlaskClient) -> None:
    """POST /api/cyk gặp terminal lạ phải trả ready_for_cyk=False kèm cảnh báo rõ."""
    response = client.post(
        "/api/cyk",
        json={"grammar": "S -> a", "start_symbol": "S", "word": "ax"},
    )
    data = response.get_json()

    assert response.status_code == 200
    assert data["success"] is True
    assert data["unknown_word_tokens"] == ["x"]
    assert data["ready_for_cyk"] is False
    assert "chưa thuộc tập kết thúc" in data["cyk_message"]
    for code in ("T10", "T14"):
        assert code not in data["cyk_message"]


def test_api_internal_error_returns_json(
    client: FlaskClient,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Khi backend phát sinh ngoại lệ nội bộ, API vẫn trả HTTP 500 dạng JSON thay vì HTML."""
    import app.routes as routes_module

    def boom(*_args, **_kwargs):
        raise RuntimeError("Simulated internal failure")

    monkeypatch.setattr(routes_module, "parseGrammar", boom)

    response = client.post(
        "/api/parse",
        json={"grammar": "S -> a", "start_symbol": "S", "word": "a"},
    )
    data = response.get_json()

    assert response.status_code == 500
    assert response.is_json is True
    assert data["success"] is False
    assert data["errors"][0]["code"] == "INTERNAL_ERROR"
