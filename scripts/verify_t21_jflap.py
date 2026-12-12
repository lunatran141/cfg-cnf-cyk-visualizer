"""Đối chứng API thật với BruteParser trong JFLAP.jar (không dùng GUI)."""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import create_app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jar", required=True, type=Path)
    parser.add_argument("--java", default="java")
    parser.add_argument("--output", type=Path, default=ROOT / "docs/contributions/TV4/evidence/T21/jflap/verification.json")
    args = parser.parse_args()
    grammar_file = ROOT / "docs/contributions/TV4/evidence/T21/jflap/t21-anbn.jff"
    completed = subprocess.run([
        args.java, "-Djava.awt.headless=true", "-Dfile.encoding=UTF-8", "--class-path", str(args.jar.resolve()),
        "scripts/VerifyT21Jflap.java", "docs/contributions/TV4/evidence/T21/jflap/t21-anbn.jff",
        "aabb", "aab", "EPSILON",
    ], cwd=ROOT, capture_output=True, timeout=45)
    stdout = completed.stdout.decode("utf-8", errors="replace")
    stderr = completed.stderr.decode("utf-8", errors="replace")
    if completed.returncode:
        raise RuntimeError(stdout + stderr)
    matches = re.findall(r"word=(\w+); accepted=(true|false); nodes=(\d+)", stdout)
    if len(matches) != 3:
        raise RuntimeError("Thiếu kết quả thực tế từ JFLAP: " + stdout)
    client = create_app({"TESTING": True}).test_client()
    cases = []
    for word, accepted, nodes in matches:
        response = client.post("/api/cyk", json={
            "grammar": "S -> a S b | ε", "start_symbol": "S",
            "word": "ε" if word == "EPSILON" else word,
        })
        data = response.get_json()
        assert response.status_code == 200 and data["success"], data
        cases.append({"word": "ε" if word == "EPSILON" else word,
                      "jflap_accepted": accepted == "true", "app_accepted": data["accepted"],
                      "match": data["accepted"] == (accepted == "true"), "jflap_nodes": int(nodes),
                      "tokens": data["word_tokens"], "is_cnf": data["is_cnf"]})
    report = {
        "checked_at": datetime.now(timezone(timedelta(hours=7))).isoformat(),
        "method": "JFLAP BruteParser in headless Java; application Flask test client",
        "jar_sha256": hashlib.sha256(args.jar.read_bytes()).hexdigest(),
        "jff_sha256": hashlib.sha256(grammar_file.read_bytes()).hexdigest(),
        "grammar": "S -> a S b | ε", "cases": cases,
        "jflap_stdout": stdout, "all_match": all(c["match"] for c in cases),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True, indent=2))
    if not report["all_match"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
