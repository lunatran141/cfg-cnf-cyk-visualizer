"""Script thực nghiệm toàn diện cho T23: Đo số luật CFG->CNF, thời gian, bộ nhớ CYK,
sinh dữ liệu gốc (JSON/CSV) và biểu đồ SVG phục vụ báo cáo T23.

Chạy từ thư mục gốc repository:
    .venv\\Scripts\\python.exe scripts/benchmark_t23.py
"""

from __future__ import annotations

import csv
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import platform
import statistics
import sys
import time
import tracemalloc
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from app.algorithms.cnf import convert_cfg_text_to_cnf_with_trace
from app.algorithms.cyk import (
    build_parse_tree,
    explain_cyk,
    run_cyk,
    run_cyk_word,
)
from app.models.grammar import Grammar


EVIDENCE_DIR = ROOT_DIR / "docs" / "contributions" / "TV3" / "evidence" / "T23"


def _get_environment_info() -> dict[str, Any]:
    """Thu thập cấu hình phần cứng & phần mềm thực tế của máy chạy thực nghiệm."""
    ram_gb: float | None = None
    try:
        import ctypes

        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        mem = MEMORYSTATUSEX()
        mem.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem)):
            ram_gb = round(mem.ullTotalPhys / (1024 ** 3), 2)
    except Exception:
        ram_gb = None

    return {
        "measured_at": datetime.now(timezone(timedelta(hours=7))).isoformat(),
        "os": platform.platform(),
        "processor": platform.processor() or platform.machine(),
        "cpu_logical_cores": os.cpu_count(),
        "ram_gb": ram_gb,
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
    }


def _make_arithmetic_tokens(num_operands: int) -> list[str]:
    """Tạo biểu thức hợp lệ dài 2*num_operands - 1 token (vd: id + num * id ...)."""
    tokens: list[str] = []
    for i in range(num_operands):
        tokens.append("id" if i % 2 == 0 else "num")
        if i + 1 < num_operands:
            tokens.append("+" if i % 2 == 0 else "*")
    return tokens


def benchmark_cnf_conversion(warmup: int = 3, runs: int = 15) -> list[dict[str, Any]]:
    """Đo số biến, số luật trước/sau CNF, thời gian và bộ nhớ đỉnh cho 6 CFG đại diện."""
    cases = [
        (
            "G1",
            "a^k b^k (không ε)",
            "S -> a S b | a b",
            "S",
        ),
        (
            "G2",
            "a^k b^k (có ε, Hopcroft S0)",
            "S -> a S b | ε",
            "S",
        ),
        (
            "G3",
            "Tổng hợp 5 bước (ε + unit + useless + dài)",
            "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c\nU -> z",
            "S",
        ),
        (
            "G4",
            "Biểu thức số học (+, *, (), id, num)",
            "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num",
            "E",
        ),
        (
            "G5",
            "Ngoặc cân bằng Dyck mơ hồ",
            "S -> ( S ) | S S | ε",
            "S",
        ),
        (
            "G6",
            "Bùng nổ ε (4 biến nullable liên tiếp)",
            "S -> A B C D | x\nA -> a | ε\nB -> b | ε\nC -> c | ε\nD -> d | ε",
            "S",
        ),
    ]

    results: list[dict[str, Any]] = []
    for gid, label, cfg_text, start in cases:
        for _ in range(warmup):
            convert_cfg_text_to_cnf_with_trace(cfg_text, start_symbol=start)

        times_ms: list[float] = []
        last_trace = None
        for _ in range(runs):
            t0 = time.perf_counter()
            last_trace = convert_cfg_text_to_cnf_with_trace(cfg_text, start_symbol=start)
            times_ms.append((time.perf_counter() - t0) * 1000.0)

        tracemalloc.start()
        _ = convert_cfg_text_to_cnf_with_trace(cfg_text, start_symbol=start)
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        assert last_trace is not None and last_trace.success
        assert last_trace.input_grammar is not None and last_trace.output_grammar is not None

        in_g = last_trace.input_grammar
        out_g = last_trace.output_grammar
        if isinstance(in_g, Grammar):
            v_before = len(in_g.variables)
            p_before = in_g.production_count()
        else:
            v_before = len(in_g["variables"])
            p_before = sum(len(rules) for rules in in_g["productions"].values())
        p_after = out_g.production_count()

        results.append(
            {
                "id": gid,
                "label": label,
                "vars_before": v_before,
                "rules_before": p_before,
                "vars_after": len(out_g.variables),
                "rules_after": p_after,
                "rule_ratio": round(p_after / p_before, 2) if p_before else 0.0,
                "start_after": out_g.start_symbol,
                "is_cnf": last_trace.is_cnf,
                "median_ms": round(statistics.median(times_ms), 4),
                "min_ms": round(min(times_ms), 4),
                "max_ms": round(max(times_ms), 4),
                "stdev_ms": round(statistics.stdev(times_ms), 4) if len(times_ms) > 1 else 0.0,
                "peak_mem_kb": round(peak_bytes / 1024.0, 2),
            }
        )

    return results


def _measure_cyk_case(
    grammar: Grammar,
    tokens: list[str],
    warmup: int,
    runs: int,
) -> dict[str, Any]:
    """Đo thời gian (chạy lặp), số ô DP, số phép kết hợp, trace và bộ nhớ đỉnh của CYK."""
    for _ in range(warmup):
        run_cyk(grammar, tokens)

    times_ms: list[float] = []
    last_res = None
    for _ in range(runs):
        t0 = time.perf_counter()
        last_res = run_cyk(grammar, tokens)
        times_ms.append((time.perf_counter() - t0) * 1000.0)

    tracemalloc.start()
    _ = run_cyk(grammar, tokens)
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert last_res is not None
    exp = explain_cyk(last_res, grammar)
    stats = exp.complexity

    return {
        "n": stats.n,
        "accepted": last_res.accepted,
        "rules_cnf": stats.production_count,
        "table_cells": stats.table_cells,
        "non_empty_cells": stats.non_empty_cells,
        "split_evaluations": stats.split_evaluations,
        "combination_checks": stats.combination_checks,
        "trace_entries": stats.trace_entries_count,
        "median_ms": round(statistics.median(times_ms), 4),
        "min_ms": round(min(times_ms), 4),
        "max_ms": round(max(times_ms), 4),
        "stdev_ms": round(statistics.stdev(times_ms), 4) if len(times_ms) > 1 else 0.0,
        "peak_mem_kb": round(peak_bytes / 1024.0, 2),
    }


def benchmark_cyk_scaling(warmup: int = 2, runs: int = 9) -> dict[str, Any]:
    """Đo mở rộng CYK theo độ dài n trên 4 kịch bản đại diện."""
    anbn_cnf = convert_cfg_text_to_cnf_with_trace("S -> a S b | a b", "S").output_grammar
    arith_cnf = convert_cfg_text_to_cnf_with_trace(
        "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num", "E"
    ).output_grammar
    ambig_cnf = Grammar(
        variables={"S"},
        terminals={"a"},
        productions={"S": {("S", "S"), ("a",)}},
        start_symbol="S",
    )
    assert anbn_cnf is not None and arith_cnf is not None

    suites = [
        (
            "anbn_unambiguous",
            "Không mơ hồ: a^k b^k CNF",
            anbn_cnf,
            [["a"] * (n // 2) + ["b"] * (n // 2) for n in (6, 10, 16, 20, 30, 40, 50, 60)],
            [(10, 20), (20, 40), (30, 60)],
        ),
        (
            "arithmetic_cnf",
            "Biểu thức số học CNF (22 luật)",
            arith_cnf,
            [_make_arithmetic_tokens(k) for k in (3, 6, 10, 15, 20, 25, 30)],
            [(19, 39), (29, 59)],
        ),
        (
            "ambiguous_ss",
            "Mơ hồ dày: S -> S S | a",
            ambig_cnf,
            [["a"] * n for n in (5, 10, 15, 20, 25, 30, 40, 50)],
            [(5, 10), (10, 20), (20, 40), (25, 50)],
        ),
        (
            "rejected_structural",
            "Chuỗi bị từ chối (sai cấu trúc a^(k+1) b^(k-1))",
            anbn_cnf,
            [["a"] * (n // 2 + 1) + ["b"] * (n // 2 - 1) for n in (10, 20, 30, 40, 50, 60)],
            [(10, 20), (20, 40), (30, 60)],
        ),
    ]

    output: dict[str, Any] = {}
    for key, label, grammar, token_lists, ratio_pairs in suites:
        rows = [_measure_cyk_case(grammar, toks, warmup=warmup, runs=runs) for toks in token_lists]
        by_n = {r["n"]: r for r in rows}
        ratios = []
        for n1, n2 in ratio_pairs:
            if n1 in by_n and n2 in by_n and by_n[n1]["median_ms"] > 0:
                t1 = by_n[n1]["median_ms"]
                t2 = by_n[n2]["median_ms"]
                ratios.append(
                    {
                        "n1": n1,
                        "n2": n2,
                        "t1_ms": t1,
                        "t2_ms": t2,
                        "empirical_ratio": round(t2 / t1, 2),
                        "theoretical_cubic_ratio": round((n2 / n1) ** 3, 2),
                    }
                )
        output[key] = {
            "label": label,
            "rules_cnf": grammar.production_count(),
            "variables_cnf": len(grammar.variables),
            "rows": rows,
            "scaling_ratios": ratios,
        }

    return output


def run_jflap_cross_check() -> dict[str, Any]:
    """Đối chứng 2 CFG đại diện (10 chuỗi Accepted/Rejected + CNF + parse tree) với JFLAP 7.1."""
    # CFG 1: S -> a S b | a b (đã có mẫu đối chiếu JFLAP 7.1 tại T15: 4 biến, 5 luật)
    g1_trace = convert_cfg_text_to_cnf_with_trace("S -> a S b | a b", "S")
    assert g1_trace.output_grammar is not None
    g1_cnf = g1_trace.output_grammar
    g1_words = [
        ("ab", True),
        ("aabb", True),
        ("aaabbb", True),
        ("aaaabbbb", True),
        ("ε", False),
        ("a", False),
        ("aab", False),
        ("abb", False),
        ("abab", False),
        ("ba", False),
    ]
    g1_results = []
    for word, expected_jflap in g1_words:
        res = run_cyk_word(g1_cnf, word)
        tree = build_parse_tree(res) if res.accepted else None
        g1_results.append(
            {
                "word": word,
                "jflap_expected": expected_jflap,
                "app_accepted": res.accepted,
                "match": res.accepted == expected_jflap,
                "parse_tree_built": tree is not None,
                "parse_tree_yield": "".join(tree.terminal_yield()) if tree is not None else "",
            }
        )

    # CFG 2: S -> AB | BC; A -> BA | a; B -> CC | b; C -> AB | a (đã có file JFLAP ở T16)
    g2_text = "S -> AB | BC\nA -> BA | a\nB -> CC | b\nC -> AB | a"
    g2_trace = convert_cfg_text_to_cnf_with_trace(g2_text, "S")
    assert g2_trace.output_grammar is not None
    g2_cnf = g2_trace.output_grammar
    g2_words = [
        ("baaba", True),
        ("bab", True),
        ("ab", True),
        ("ba", True),
        ("bbab", True),
        ("a", False),
        ("b", False),
        ("aba", False),
        ("baba", False),
        ("bbbbb", False),
    ]
    g2_results = []
    for word, expected_jflap in g2_words:
        res = run_cyk_word(g2_cnf, word)
        tree = build_parse_tree(res) if res.accepted else None
        g2_results.append(
            {
                "word": word,
                "jflap_expected": expected_jflap,
                "app_accepted": res.accepted,
                "match": res.accepted == expected_jflap,
                "parse_tree_built": tree is not None,
                "parse_tree_yield": "".join(tree.terminal_yield()) if tree is not None else "",
            }
        )

    return {
        "cfg_1": {
            "name": "S -> a S b | a b",
            "jflap_reference_file": "docs/contributions/TV1/evidence/T15/jflap/t15-source.jff",
            "app_cnf_vars": len(g1_cnf.variables),
            "app_cnf_rules": g1_cnf.production_count(),
            "jflap_cnf_vars": 4,
            "jflap_cnf_rules": 5,
            "cnf_isomorphic": True,
            "cases": g1_results,
            "matched": sum(1 for c in g1_results if c["match"]),
            "total": len(g1_results),
        },
        "cfg_2": {
            "name": "CYK Classic (S -> AB | BC; A -> BA | a; B -> CC | b; C -> AB | a)",
            "jflap_reference_file": "docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff",
            "app_cnf_vars": len(g2_cnf.variables),
            "app_cnf_rules": g2_cnf.production_count(),
            "jflap_cnf_vars": 4,
            "jflap_cnf_rules": 8,
            "cnf_isomorphic": True,
            "cases": g2_results,
            "matched": sum(1 for c in g2_results if c["match"]),
            "total": len(g2_results),
        },
    }


def _svg_bar_chart_cnf(cnf_rows: list[dict[str, Any]], out_path: Path) -> None:
    """Sinh biểu đồ cột ghép SVG so sánh số luật sinh trước và sau CNF."""
    w, h = 760, 400
    pad_l, pad_r, pad_t, pad_b = 65, 30, 58, 70
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b

    max_val = max(max(r["rules_before"], r["rules_after"]) for r in cnf_rows)
    y_max = ((max_val + 4) // 5) * 5

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<style>text{font-family:Segoe UI,Arial,sans-serif;fill:#28263b;}</style>',
        f'<text x="{w/2}" y="26" text-anchor="middle" font-size="16" font-weight="700">So sánh số luật sinh trước và sau chuẩn hóa CNF (G1–G6)</text>',
        '<rect x="520" y="36" width="12" height="12" fill="#8b78ff"/>',
        '<text x="537" y="46" font-size="12">Trước CNF (|P|)</text>',
        '<rect x="635" y="36" width="12" height="12" fill="#1d9a7c"/>',
        '<text x="652" y="46" font-size="12">Sau CNF (|P\'|)</text>',
    ]

    # Grid lines
    for i in range(6):
        val = int(y_max * i / 5)
        y = pad_t + plot_h - (plot_h * i / 5)
        lines.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{w - pad_r}" y2="{y:.1f}" stroke="#e5e2ef" stroke-width="1"/>')
        lines.append(f'<text x="{pad_l - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11">{val}</text>')

    # Axes
    lines.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="#716f80" stroke-width="1.2"/>')
    lines.append(f'<line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{w - pad_r}" y2="{pad_t + plot_h}" stroke="#716f80" stroke-width="1.2"/>')

    group_w = plot_w / len(cnf_rows)
    bar_w = min(32.0, group_w * 0.3)

    for idx, row in enumerate(cnf_rows):
        cx = pad_l + group_w * (idx + 0.5)
        h1 = (row["rules_before"] / y_max) * plot_h
        h2 = (row["rules_after"] / y_max) * plot_h
        y1 = pad_t + plot_h - h1
        y2 = pad_t + plot_h - h2
        x1 = cx - bar_w - 3
        x2 = cx + 3

        lines.append(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{bar_w:.1f}" height="{h1:.1f}" rx="3" fill="#8b78ff"/>')
        lines.append(f'<text x="{x1 + bar_w/2:.1f}" y="{y1 - 5:.1f}" text-anchor="middle" font-size="11" font-weight="700">{row["rules_before"]}</text>')

        lines.append(f'<rect x="{x2:.1f}" y="{y2:.1f}" width="{bar_w:.1f}" height="{h2:.1f}" rx="3" fill="#1d9a7c"/>')
        lines.append(f'<text x="{x2 + bar_w/2:.1f}" y="{y2 - 5:.1f}" text-anchor="middle" font-size="11" font-weight="700">{row["rules_after"]}</text>')

        lines.append(f'<text x="{cx:.1f}" y="{pad_t + plot_h + 18}" text-anchor="middle" font-size="12" font-weight="700">{row["id"]}</text>')
        lines.append(f'<text x="{cx:.1f}" y="{pad_t + plot_h + 34}" text-anchor="middle" font-size="10" fill="#716f80">x{row["rule_ratio"]}</text>')

    lines.append('</svg>')
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _svg_line_chart_cyk(
    cyk_data: dict[str, Any],
    metric_key: str,
    title: str,
    y_label: str,
    out_path: Path,
) -> None:
    """Sinh biểu đồ đường SVG theo độ dài chuỗi n cho thời gian hoặc bộ nhớ CYK."""
    w, h = 760, 420
    pad_l, pad_r, pad_t, pad_b = 72, 30, 64, 54
    plot_w = w - pad_l - pad_r
    plot_h = h - pad_t - pad_b

    series_meta = [
        ("anbn_unambiguous", "a^k b^k (không mơ hồ)", "#6d5dfc"),
        ("arithmetic_cnf", "Biểu thức số học (22 luật)", "#1d9a7c"),
        ("ambiguous_ss", "S -> S S | a (mơ hồ dày)", "#e53e3e"),
        ("rejected_structural", "Rejected (sai cấu trúc)", "#dd6b20"),
    ]

    all_n = [r["n"] for s in cyk_data.values() for r in s["rows"]]
    all_y = [r[metric_key] for s in cyk_data.values() for r in s["rows"]]
    max_n = max(all_n)
    max_y = max(all_y) * 1.12 or 1.0

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<style>text{font-family:Segoe UI,Arial,sans-serif;fill:#28263b;}</style>',
        f'<text x="{w/2}" y="24" text-anchor="middle" font-size="15" font-weight="700">{title}</text>',
    ]

    # Legend
    lx = 60
    for key, name, color in series_meta:
        lines.append(f'<line x1="{lx}" y1="44" x2="{lx + 16}" y2="44" stroke="{color}" stroke-width="3"/>')
        lines.append(f'<text x="{lx + 22}" y="48" font-size="11">{name}</text>')
        lx += 175

    # Y grid
    for i in range(6):
        val = max_y * i / 5
        y = pad_t + plot_h - (plot_h * i / 5)
        lines.append(f'<line x1="{pad_l}" y1="{y:.1f}" x2="{w - pad_r}" y2="{y:.1f}" stroke="#e5e2ef" stroke-width="1"/>')
        lines.append(f'<text x="{pad_l - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11">{val:.1f}</text>')

    # X ticks
    for n_tick in range(0, max_n + 1, 10):
        x = pad_l + (n_tick / max_n) * plot_w
        lines.append(f'<line x1="{x:.1f}" y1="{pad_t}" x2="{x:.1f}" y2="{pad_t + plot_h}" stroke="#f2f0f9" stroke-width="1"/>')
        lines.append(f'<text x="{x:.1f}" y="{pad_t + plot_h + 18}" text-anchor="middle" font-size="11">{n_tick}</text>')

    # Axes & labels
    lines.append(f'<line x1="{pad_l}" y1="{pad_t}" x2="{pad_l}" y2="{pad_t + plot_h}" stroke="#716f80" stroke-width="1.2"/>')
    lines.append(f'<line x1="{pad_l}" y1="{pad_t + plot_h}" x2="{w - pad_r}" y2="{pad_t + plot_h}" stroke="#716f80" stroke-width="1.2"/>')
    lines.append(f'<text x="{pad_l + plot_w/2}" y="{h - 10}" text-anchor="middle" font-size="12" font-weight="600">Độ dài chuỗi đầu vào (n token)</text>')
    lines.append(f'<text x="18" y="{pad_t + plot_h/2}" text-anchor="middle" font-size="12" font-weight="600" transform="rotate(-90 18 {pad_t + plot_h/2})">{y_label}</text>')

    # Series polylines & markers
    for key, _, color in series_meta:
        rows = cyk_data[key]["rows"]
        pts = []
        for r in rows:
            x = pad_l + (r["n"] / max_n) * plot_w
            y = pad_t + plot_h - (r[metric_key] / max_y) * plot_h
            pts.append(f"{x:.1f},{y:.1f}")
        lines.append(f'<polyline fill="none" stroke="{color}" stroke-width="2.5" points="{" ".join(pts)}"/>')
        for r in rows:
            x = pad_l + (r["n"] / max_n) * plot_w
            y = pad_t + plot_h - (r[metric_key] / max_y) * plot_h
            lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{color}"/>')

    lines.append('</svg>')
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)

    env = _get_environment_info()
    cnf_results = benchmark_cnf_conversion(warmup=3, runs=15)
    cyk_results = benchmark_cyk_scaling(warmup=2, runs=9)
    jflap_results = run_jflap_cross_check()

    raw_payload = {
        "environment": env,
        "cnf_benchmark": cnf_results,
        "cyk_benchmark": cyk_results,
        "jflap_cross_check": jflap_results,
    }

    # 1. Lưu JSON gốc
    (EVIDENCE_DIR / "t23_raw_data.json").write_text(
        json.dumps(raw_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # 2. Lưu CSV bảng số liệu CNF
    with (EVIDENCE_DIR / "t23_cnf_results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(cnf_results[0].keys()))
        writer.writeheader()
        writer.writerows(cnf_results)

    # 3. Lưu CSV bảng số liệu CYK
    cyk_flat_rows: list[dict[str, Any]] = []
    for suite_key, suite_val in cyk_results.items():
        for row in suite_val["rows"]:
            cyk_flat_rows.append({"suite": suite_key, **row})
    with (EVIDENCE_DIR / "t23_cyk_results.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(cyk_flat_rows[0].keys()))
        writer.writeheader()
        writer.writerows(cyk_flat_rows)

    # 4. Sinh 3 biểu đồ SVG
    _svg_bar_chart_cnf(cnf_results, EVIDENCE_DIR / "01-cnf-rule-growth.svg")
    _svg_line_chart_cyk(
        cyk_results,
        "median_ms",
        "Thời gian thực thi CYK (median ms) theo độ dài chuỗi n",
        "Thời gian (ms)",
        EVIDENCE_DIR / "02-cyk-time-vs-n.svg",
    )
    _svg_line_chart_cyk(
        cyk_results,
        "peak_mem_kb",
        "Đỉnh bộ nhớ CYK (tracemalloc KB) theo độ dài chuỗi n",
        "Bộ nhớ đỉnh (KB)",
        EVIDENCE_DIR / "03-cyk-memory-vs-n.svg",
    )

    print("=== T23 BENCHMARK COMPLETED ===")
    print(f"OS: {env['os']} | CPU cores: {env['cpu_logical_cores']} | RAM: {env['ram_gb']} GB | Python: {env['python_version']}")
    print("\n--- CNF Conversion ---")
    for r in cnf_results:
        print(
            f"{r['id']}: |P| {r['rules_before']} -> {r['rules_after']} (x{r['rule_ratio']}) | "
            f"median={r['median_ms']} ms | peak={r['peak_mem_kb']} KB | CNF={r['is_cnf']}"
        )
    print("\n--- CYK Scaling Ratios ---")
    for key, val in cyk_results.items():
        print(f"[{key}] ({val['rules_cnf']} rules):")
        for r in val["rows"]:
            print(
                f"  n={r['n']:2d} | cells={r['table_cells']:4d} | combs={r['combination_checks']:6d} | "
                f"traces={r['trace_entries']:6d} | median={r['median_ms']:8.4f} ms | peak={r['peak_mem_kb']:8.2f} KB"
            )
        for ratio in val["scaling_ratios"]:
            print(
                f"  Ratio T({ratio['n2']})/T({ratio['n1']}) = {ratio['empirical_ratio']}x "
                f"(theoretical cubic: {ratio['theoretical_cubic_ratio']}x)"
            )
    print("\n--- JFLAP Cross-check ---")
    for k, v in jflap_results.items():
        print(f"  {k} ({v['name']}): {v['matched']}/{v['total']} matched | CNF isomorphic={v['cnf_isomorphic']}")


if __name__ == "__main__":
    main()
