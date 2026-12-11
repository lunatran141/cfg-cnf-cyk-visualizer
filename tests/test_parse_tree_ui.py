"""T19: template, tài nguyên UI và contract API cho cây/explanation."""
from html.parser import HTMLParser
from pathlib import Path
import shutil
import subprocess

import pytest

from app import create_app


class PageElements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.scripts = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])


@pytest.fixture()
def client():
    return create_app({"TESTING": True}).test_client()


def test_t19_template_regions_and_script_order(client):
    response = client.get("/")
    assert response.status_code == 200
    page = PageElements()
    page.feed(response.get_data(as_text=True))
    assert len(page.ids) == len(set(page.ids))
    required = {
        "cyk-card", "cyk-membership-badge", "cyk-ambiguity-badge",
        "cyk-status-message", "cyk-explanation-details", "cyk-complexity-box",
        "parse-tree-card", "parse-tree-empty", "parse-tree-layout",
        "parse-tree-viewport", "parse-tree-svg", "parse-tree-inspector",
        "tree-zoom-out", "tree-zoom-in", "tree-zoom-reset", "tree-zoom-label",
    }
    assert required <= set(page.ids)
    tree_script = next(i for i, src in enumerate(page.scripts) if "/parse-tree.js" in src)
    app_script = next(i for i, src in enumerate(page.scripts) if "/app.js" in src)
    assert tree_script < app_script


@pytest.mark.parametrize("path", [
    "/static/js/parse-tree.js", "/static/js/app.js", "/static/css/style.css",
])
def test_t19_assets_are_served(client, path):
    response = client.get(path)
    assert response.status_code == 200
    assert len(response.data) > 100


@pytest.mark.parametrize("grammar,start,word", [
    ("S -> AB | BC\nA -> BA | a\nB -> CC | b\nC -> AB | a", "S", "baaba"),
    ("E -> E + T | T\nT -> T * id | id", "E", "id + id * id"),
    ("S -> a S b | ε", "S", "ε"),
    ("S -> SS | a", "S", "aaaa"),
    ("S0 -> AB\nA -> a\nB -> b", "S0", "ab"),
    ("S -> AB\nA -> a\nB -> AB | b", "S", "a" * 19 + "b"),
])
def test_t19_accepted_api_supplies_tree_and_explanation(client, grammar, start, word):
    response = client.post("/api/cyk", json={
        "grammar": grammar, "start_symbol": start, "word": word,
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["accepted"] is True
    assert data["explanation"]["accepted"] is True
    assert data["explanation"]["membership"] == data["membership"] == "Accepted"
    assert data["parse_tree"]["symbol"] == data["explanation"]["start_symbol"]
    assert data["complexity"] == data["explanation"]["complexity"]
    stack = [data["parse_tree"]]
    while stack:
        node = stack.pop()
        assert {"start", "length", "rule_rhs", "source", "split", "left_cell",
                "right_cell", "is_leaf", "alternatives_count"} <= node.keys()
        stack.extend(node["children"])


@pytest.mark.parametrize("word", ["aa", "ba", "ax"])
def test_t19_rejected_api_supplies_backend_reasons(client, word):
    response = client.post("/api/cyk", json={
        "grammar": "S -> AB\nA -> a\nB -> b", "word": word,
    })
    assert response.status_code == 200
    data = response.get_json()
    assert data["accepted"] is False
    assert data["parse_tree"] is None
    assert data["explanation"]["membership"] == "Rejected"
    assert data["explanation"]["rejection_reasons"]


def test_t19_ambiguous_counts_and_alternatives_are_distinct(client):
    data = client.post("/api/cyk", json={
        "grammar": "S -> SS | a", "word": "aaaa",
    }).get_json()
    assert data["explanation"]["is_ambiguous"] is True
    assert data["explanation"]["total_derivation_count"] == 5
    assert data["parse_tree"]["alternatives_count"] == 3
    root = next(row for row in data["cyk"]["trace"]
                if (row["start"], row["length"], row["variable"]) == (0, 4, "S"))
    assert {entry["split"] for entry in root["entries"]} == {1, 2, 3}


@pytest.mark.parametrize("payload", [
    {"grammar": "S A", "word": "a"},
    {"grammar": "S -> a", "word": " "},
    {"grammar": "S -> a", "start_symbol": "Z", "word": "a"},
])
def test_t19_invalid_input_has_null_tree_and_explanation(client, payload):
    response = client.post("/api/cyk", json=payload)
    assert response.status_code == 400
    data = response.get_json()
    assert data["success"] is False
    assert data["parse_tree"] is None
    assert data["explanation"]["input_errors"]


def test_t19_non_json_has_consistent_schema(client):
    response = client.post("/api/cyk", data="bad input", content_type="text/plain")
    assert response.status_code == 400
    assert response.get_json()["parse_tree"] is None


def test_t19_internal_error_clears_tree_contract(client, monkeypatch):
    import app.routes as routes

    def fail(*args, **kwargs):
        raise RuntimeError("simulated backend failure")

    monkeypatch.setattr(routes, "run_cyk", fail)
    response = client.post("/api/cyk", json={"grammar": "S -> a", "word": "a"})
    assert response.status_code == 500
    data = response.get_json()
    assert data["parse_tree"] is None
    assert data["explanation"]["input_errors"]


def test_t19_javascript_layout_and_trace_contract():
    node = shutil.which("node")
    if not node:
        pytest.skip("Cần Node.js để chạy test hình học layout; vẫn cần kiểm tra trình duyệt.")
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [node, "--test", "tests/test_parse_tree_view.cjs"],
        cwd=root, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stdout + result.stderr
