"""T21A: hợp đồng API, lỗi có thể phục hồi và luồng parser -> cây."""
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest

from app import create_app
import app.routes as routes


@pytest.fixture()
def client():
    return create_app({"TESTING": True}).test_client()


ENDPOINTS = ["/api/parse", "/api/cnf", "/api/cyk"]
VALID = {"grammar": "S -> a S b | ε", "start_symbol": "S", "word": "aabb"}


def assert_error(response, status, code, cyk=False):
    assert response.status_code == status
    assert response.is_json
    data = response.get_json()
    assert data["success"] is False
    assert data["errors"][0]["code"] == code
    assert data["errors"][0]["message"]
    if cyk:
        assert data["parse_tree"] is None
        assert data["explanation"]["accepted"] is False
        assert data["complexity"] is not None


@pytest.mark.parametrize("endpoint", ENDPOINTS)
@pytest.mark.parametrize("payload", [None, [], [1], "text", 1, True])
def test_t21_json_object_required(client, endpoint, payload):
    response = client.post(endpoint, data=json.dumps(payload), content_type="application/json")
    assert_error(response, 400, "INVALID_JSON", endpoint.endswith("cyk"))


@pytest.mark.parametrize("endpoint", ENDPOINTS)
@pytest.mark.parametrize("raw,mime", [("{", "application/json"), ("grammar", "text/plain")])
def test_t21_malformed_json_and_content_type(client, endpoint, raw, mime):
    assert_error(client.post(endpoint, data=raw, content_type=mime), 400, "INVALID_JSON",
                 endpoint.endswith("cyk"))


@pytest.mark.parametrize("endpoint", ENDPOINTS)
@pytest.mark.parametrize("field,value", [("grammar", []), ("word", 12), ("start_symbol", ["S"])])
def test_t21_field_types(client, endpoint, field, value):
    assert_error(client.post(endpoint, json={**VALID, field: value}), 400,
                 "INVALID_INPUT_TYPE", endpoint.endswith("cyk"))


def test_t21_parse_cnf_cyk_share_tokens_and_validated_start(client):
    parsed = client.post("/api/parse", json=VALID).get_json()
    cnf = client.post("/api/cnf", json=VALID).get_json()
    cyk = client.post("/api/cyk", json=VALID).get_json()
    assert parsed["success"] and cnf["success"] and cyk["success"]
    assert parsed["word_tokens"] == cnf["word_tokens"] == cyk["cyk"]["table"]["tokens"] == list("aabb")
    assert cnf["is_cnf"] is cyk["is_cnf"] is True
    assert cnf["cnf_grammar"] == cyk["cnf_grammar"]
    assert cyk["cnf_grammar"]["start_symbol"] == cyk["cyk"]["start_symbol"]
    assert cyk["accepted"] is cyk["explanation"]["accepted"] is True
    leaves, pending = [], [cyk["parse_tree"]]
    while pending:
        node = pending.pop()
        if not node["children"]:
            leaves.append(node["symbol"])
        pending.extend(reversed(node["children"]))
    assert leaves == cyk["word_tokens"]


def test_t21_demo_sequence_recovers_without_shared_results(client):
    for word, expected in [("aabb", True), ("aab", False), ("ε", True), ("ax", False)]:
        response = client.post("/api/cyk", json={**VALID, "word": word})
        assert response.status_code == 200
        data = response.get_json()
        assert data["accepted"] is expected
        assert (data["parse_tree"] is not None) is expected
    bad = client.post("/api/cyk", json={**VALID, "grammar": "S a S b | ε"})
    assert_error(bad, 400, "MISSING_ARROW", True)
    assert client.post("/api/cyk", json=VALID).get_json()["accepted"] is True


def test_t21_token_limit_checked_before_conversion(client, monkeypatch):
    def forbidden(*args):
        pytest.fail("Không được chuyển CNF khi số token vượt giới hạn")
    monkeypatch.setattr(routes, "_run_cnf_pipeline_with_grammar", forbidden)
    assert_error(client.post("/api/cyk", json={**VALID, "word": "a" * 61}),
                 413, "PROCESSING_LIMIT_EXCEEDED", True)


def test_t21_limit_counts_tokens_instead_of_characters(client):
    response = client.post("/api/cyk", json={"grammar": "S -> SS | id", "word": " ".join(["id"] * 60)})
    assert response.status_code == 200
    assert response.get_json()["accepted"] is True
    assert response.get_json()["cyk"]["table"]["size"] == 60


def test_t21_nullable_expansion_rejected_before_remove_epsilon(client, monkeypatch):
    def forbidden(*args):
        pytest.fail("Không được sinh tập tổ hợp quá lớn")
    monkeypatch.setattr(routes, "removeEpsilon", forbidden)
    grammar = "S -> " + " ".join(["A"] * 20) + "\nA -> ε | a"
    assert_error(client.post("/api/cnf", json={**VALID, "grammar": grammar}),
                 413, "PROCESSING_LIMIT_EXCEEDED")


def test_t21_long_nonnullable_rhs_still_converts(client):
    grammar = "S -> " + " ".join(["A"] * 20) + "\nA -> a"
    response = client.post("/api/cyk", json={**VALID, "grammar": grammar, "word": "a" * 20})
    assert response.status_code == 200
    assert response.get_json()["accepted"] is True


def test_t21_intermediate_rule_budget(client, monkeypatch):
    monkeypatch.setattr(routes, "MAX_CNF_RULES", 3)
    assert_error(client.post("/api/cnf", json=VALID), 413, "PROCESSING_LIMIT_EXCEEDED")


def test_t21_work_budget_prevents_cyk(client, monkeypatch):
    monkeypatch.setattr(routes, "MAX_CYK_WORK", 1)
    monkeypatch.setattr(routes, "run_cyk", lambda *_: pytest.fail("CYK phải bị chặn"))
    assert_error(client.post("/api/cyk", json=VALID), 413, "PROCESSING_LIMIT_EXCEEDED", True)


def test_t21_invalid_cnf_never_runs_cyk(client, monkeypatch):
    original = routes._run_cnf_pipeline_with_grammar
    def invalid(grammar):
        output, data = original(grammar)
        return output, {**data, "is_cnf": False}
    monkeypatch.setattr(routes, "_run_cnf_pipeline_with_grammar", invalid)
    monkeypatch.setattr(routes, "run_cyk", lambda *_: pytest.fail("Validator chưa đạt"))
    assert_error(client.post("/api/cyk", json=VALID), 500, "CNF_VALIDATION_FAILED", True)


def test_t21_internal_error_logged_without_leaking_details(client, monkeypatch, caplog):
    def fail(*args):
        raise RuntimeError("private diagnostic marker")
    monkeypatch.setattr(routes, "build_parse_tree", fail)
    response = client.post("/api/cyk", json=VALID)
    assert_error(response, 500, "INTERNAL_ERROR", True)
    assert "private diagnostic marker" not in response.get_data(as_text=True)
    assert "private diagnostic marker" in caplog.text


def test_t21_request_controller_node():
    node = shutil.which("node")
    assert node, "T21A cần Node.js để kiểm tra timeout và phản hồi đến muộn; không được bỏ qua test này."
    result = subprocess.run(
        [node, "--test", "tests/test_app_requests.cjs"],
        cwd=Path(__file__).resolve().parents[1], capture_output=True,
        text=True, encoding="utf-8", env=os.environ.copy(), timeout=20,
    )
    assert result.returncode == 0, result.stdout + result.stderr
