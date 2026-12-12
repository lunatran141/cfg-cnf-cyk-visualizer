"""T20: template/assets và mô hình UI đối chiếu với phản hồi API thật."""
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import shutil
import subprocess

import pytest

from app import create_app


CASES = [
    ("minimal", "S -> AB\nA -> a\nB -> b", "S", "ab", True),
    ("classic", "S -> AB | BC\nA -> BA | a\nB -> CC | b\nC -> AB | a", "S", "baaba", True),
    ("arithmetic", "E -> E + T | T\nT -> T * id | id", "E", "id + id * id", True),
    ("epsilon-accepted", "S -> a S b | ε", "S", "ε", True),
    ("epsilon-rejected", "S -> AB\nA -> a\nB -> b", "S", "ε", False),
    ("ambiguous", "S -> SS | a", "S", "aaaa", True),
    ("deep-20", "S -> AB\nA -> a\nB -> AB | b", "S", "a" * 19 + "b", True),
    ("unknown-terminal", "S -> AB\nA -> a\nB -> b", "S", "ax", False),
    ("empty-top", "S -> AB\nA -> a\nB -> b", "S", "aa", False),
    ("custom-start", "S0 -> AB\nA -> a\nB -> b", "S0", "ab", True),
    ("one-token", "S -> a", "S", "a", True),
]


@pytest.fixture()
def client():
    return create_app({"TESTING": True}).test_client()


class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.scripts = []
        self.styles = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if tag == "script" and attrs.get("src"):
            self.scripts.append(attrs["src"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.styles.append(attrs["href"])


def test_t20_regions_script_order_and_t19_coexist(client):
    response = client.get("/")
    assert response.status_code == 200
    page = Elements()
    page.feed(response.get_data(as_text=True))
    assert len(page.ids) == len(set(page.ids))
    assert {"cyk-table-card", "cyk-table-layout", "cyk-table-viewport", "cyk-table-grid",
            "cyk-cell-inspector", "cyk-step-progress", "cyk-step-message", "cyk-table-empty",
            "cyk-step-next", "cyk-step-prev", "cyk-step-reset", "cyk-step-finish",
            "parse-tree-card", "cyk-card"} <= set(page.ids)
    index = lambda name: next(i for i, src in enumerate(page.scripts) if name in src)
    assert index("cyk-table.js") < index("/app.js")
    assert index("parse-tree.js") < index("/app.js")
    assert any("cyk-table.css" in href for href in page.styles)


@pytest.mark.parametrize("path,mime", [
    ("/static/js/cyk-table.js", "javascript"),
    ("/static/css/cyk-table.css", "text/css"),
])
def test_t20_assets(client, path, mime):
    response = client.get(path)
    assert response.status_code == 200
    assert mime in response.content_type


@pytest.mark.parametrize("name,grammar,start,word,accepted", CASES, ids=[x[0] for x in CASES])
def test_t20_real_table_and_trace_contract(client, name, grammar, start, word, accepted):
    response = client.post("/api/cyk", json={"grammar": grammar, "start_symbol": start, "word": word})
    assert response.status_code == 200
    data = response.get_json()
    assert data["accepted"] is accepted
    assert data["explanation"]["accepted"] is accepted
    assert (data["parse_tree"] is not None) is accepted
    cyk = data["cyk"]
    table = cyk["table"]
    n = table["size"]
    assert len(table["tokens"]) == len(table["rows"]) == n
    assert sum(map(len, table["rows"])) == n * (n + 1) // 2
    for length, row in enumerate(table["rows"], 1):
        assert len(row) == n - length + 1
        for start_index, variables in enumerate(row):
            traced = {group["variable"] for group in cyk["trace"]
                      if (group["start"], group["length"]) == (start_index, length)}
            assert set(variables) == traced
    for group in cyk["trace"]:
        for entry in group["entries"]:
            assert (entry["start"], entry["length"], entry["variable"]) == (
                group["start"], group["length"], group["variable"])
            if entry["source"] == "binary":
                assert 1 <= entry["split"] < entry["length"]
    if n == 0:
        assert table["rows"] == [] and cyk["trace"] == []


def test_t20_node_replays_live_api_results(client, tmp_path):
    node = shutil.which("node")
    if not node:
        pytest.skip("Cần Node.js để kiểm tra tiến/lùi với dữ liệu API thật.")
    cases = []
    for name, grammar, start, word, _ in CASES:
        data = client.post("/api/cyk", json={"grammar": grammar, "start_symbol": start, "word": word}).get_json()
        cases.append({"name": name, "cyk": data["cyk"]})
    fixture_file = tmp_path / "cyk-api-cases.json"
    fixture_file.write_text(json.dumps(cases), encoding="utf-8")
    result = subprocess.run(
        [node, "--test", "tests/test_cyk_table_view.cjs"],
        cwd=Path(__file__).resolve().parents[1],
        capture_output=True, text=True, encoding="utf-8",
        env={**os.environ, "T20_API_FIXTURE_FILE": str(fixture_file)},
        timeout=30,
    )
    assert result.returncode == 0, result.stdout + result.stderr
