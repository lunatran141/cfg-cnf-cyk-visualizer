"""Script đo thời gian thực thi CYK và kích thước CFG -> CNF phục vụ mục báo cáo R13 (T16).

Chạy trực tiếp từ thư mục gốc repository:
    .venv\\Scripts\\python.exe scripts/benchmark_cyk.py
    .venv\\Scripts\\python.exe scripts/benchmark_cyk.py --warmup 1 --runs 5
"""

from __future__ import annotations

import argparse
import json
import platform
import statistics
import sys
import time
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.algorithms.cnf import convert_cfg_text_to_cnf_with_trace
from app.algorithms.cyk import run_cyk
from app.models.grammar import Grammar


def _cnf_from_text(cfg_text: str, start_symbol: str | None = None) -> Grammar:
    trace = convert_cfg_text_to_cnf_with_trace(cfg_text, start_symbol=start_symbol)
    if not trace.success or trace.output_grammar is None:
        raise RuntimeError(f"Không thể chuyển CFG sang CNF: {cfg_text!r}")
    return trace.output_grammar


def _make_arithmetic_tokens(num_operands: int) -> list[str]:
    """Tạo biểu thức hợp lệ dài 2*num_operands - 1 token (vd: id + num * id + ...)."""
    tokens: list[str] = []
    for i in range(num_operands):
        tokens.append("id" if i % 2 == 0 else "num")
        if i + 1 < num_operands:
            tokens.append("+" if i % 2 == 0 else "*")
    return tokens


def _measure_case(
    grammar: Grammar,
    tokens: list[str],
    warmup: int,
    runs: int,
) -> dict[str, object]:
    for _ in range(warmup):
        run_cyk(grammar, tokens)

    elapsed_ms: list[float] = []
    last_result = None
    for _ in range(runs):
        t0 = time.perf_counter()
        last_result = run_cyk(grammar, tokens)
        elapsed_ms.append((time.perf_counter() - t0) * 1000.0)

    assert last_result is not None
    n = len(tokens)
    total_traces = sum(len(entries) for entries in last_result.trace.values())
    return {
        "n": n,
        "accepted": last_result.accepted,
        "cells": n * (n + 1) // 2,
        "traces": total_traces,
        "median_ms": statistics.median(elapsed_ms),
        "min_ms": min(elapsed_ms),
        "max_ms": max(elapsed_ms),
    }


def run_benchmarks(warmup: int = 1, runs: int = 5) -> dict[str, object]:
    anbn_cnf = _cnf_from_text("S -> a S b | a b", start_symbol="S")
    arith_cnf = _cnf_from_text(
        "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num",
        start_symbol="E",
    )
    ambig_cnf = Grammar(
        variables={"S"},
        terminals={"a"},
        productions={"S": {("S", "S"), ("a",)}},
        start_symbol="S",
    )

    suites = [
        (
            "anbn_unambiguous",
            "Không mơ hồ: a^k b^k CNF (S -> a S b | a b)",
            anbn_cnf,
            [
                (["a"] * (n // 2) + ["b"] * (n // 2))
                for n in (6, 10, 16, 20, 24, 30, 40)
            ],
            [(20, 40)],
        ),
        (
            "arithmetic_cnf",
            "Biểu thức số học CNF (E -> E+T|T; T -> T*F|F; F -> (E)|id|num)",
            arith_cnf,
            [_make_arithmetic_tokens(k) for k in (3, 6, 10, 15, 20)],
            [(19, 39)],
        ),
        (
            "ambiguous_ss",
            "Mơ hồ dày: S -> S S | a",
            ambig_cnf,
            [["a"] * n for n in (5, 10, 15, 20, 25, 30, 40)],
            [(5, 10), (10, 20), (20, 40)],
        ),
    ]

    report: dict[str, object] = {
        "environment": {
            "platform": platform.platform(),
            "python": platform.python_version(),
            "warmup": warmup,
            "runs": runs,
        },
        "suites": [],
    }

    for suite_id, label, grammar, token_cases, ratio_pairs in suites:
        rows = [
            _measure_case(grammar, tokens, warmup=warmup, runs=runs)
            for tokens in token_cases
        ]
        by_n = {int(row["n"]): float(row["median_ms"]) for row in rows}
        ratios = {
            f"{n1}->{n2}": round(by_n[n2] / by_n[n1], 2)
            for n1, n2 in ratio_pairs
            if n1 in by_n and n2 in by_n and by_n[n1] > 0
        }
        report["suites"].append(  # type: ignore[union-attr]
            {
                "id": suite_id,
                "label": label,
                "variables": len(grammar.variables),
                "productions": grammar.production_count(),
                "rows": rows,
                "doubling_ratios": ratios,
            }
        )

    return report


def _print_report(report: dict[str, object]) -> None:
    env = report["environment"]
    print(
        f"Environment: Python {env['python']} | {env['platform']} | "  # type: ignore[index]
        f"warmup={env['warmup']}, runs={env['runs']} (median)"  # type: ignore[index]
    )
    print()

    for suite in report["suites"]:  # type: ignore[union-attr]
        print(
            f"[{suite['id']}] {suite['label']} "
            f"(|V|={suite['variables']}, |P|={suite['productions']})"
        )
        print(f"{'n':>4}  {'cells':>6}  {'traces':>8}  {'median(ms)':>10}  {'accepted':>8}")
        for row in suite["rows"]:
            print(
                f"{row['n']:>4}  {row['cells']:>6}  {row['traces']:>8}  "
                f"{row['median_ms']:>10.3f}  {str(row['accepted']):>8}"
            )
        if suite["doubling_ratios"]:
            ratio_text = ", ".join(
                f"{pair}: {val:.2f}x" for pair, val in suite["doubling_ratios"].items()
            )
            print(f"Doubling ratios: {ratio_text}")
        print()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Đo thời gian chạy thực nghiệm CYK cho báo cáo R13 (T16)."
    )
    parser.add_argument("--warmup", type=int, default=1, help="Số lần chạy làm nóng.")
    parser.add_argument(
        "--runs", type=int, default=5, help="Số lần đo để lấy trung vị (median)."
    )
    parser.add_argument(
        "--json", action="store_true", help="Xuất kết quả dạng JSON."
    )
    args = parser.parse_args()

    report = run_benchmarks(warmup=args.warmup, runs=args.runs)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        _print_report(report)


if __name__ == "__main__":
    main()
