"""Kiểm thử tự động cho script thực nghiệm T23 (scripts/benchmark_t23.py)."""

import csv
import json
from pathlib import Path

from scripts import benchmark_t23


def test_t23_cnf_benchmark_all_six_grammars_valid() -> None:
    """Cả 6 grammar đại diện (G1–G6) phải chuyển đổi thành công sang CNF hợp lệ."""
    results = benchmark_t23.benchmark_cnf_conversion(warmup=0, runs=1)

    assert len(results) == 6
    required_fields = {
        "id",
        "label",
        "vars_before",
        "rules_before",
        "vars_after",
        "rules_after",
        "rule_ratio",
        "start_after",
        "is_cnf",
        "median_ms",
        "min_ms",
        "max_ms",
        "stdev_ms",
        "peak_mem_kb",
    }
    for row in results:
        assert required_fields.issubset(row.keys())
        assert row["is_cnf"] is True
        assert row["rules_after"] > 0
        assert row["median_ms"] >= 0
        assert row["peak_mem_kb"] >= 0


def test_t23_cyk_scaling_table_cells_and_metrics() -> None:
    """Số ô DP của mọi điểm đo CYK phải luôn bằng n * (n + 1) // 2."""
    cyk_data = benchmark_t23.benchmark_cyk_scaling(warmup=0, runs=1)

    assert set(cyk_data.keys()) == {
        "anbn_unambiguous",
        "arithmetic_cnf",
        "ambiguous_ss",
        "rejected_structural",
    }
    for suite in cyk_data.values():
        assert len(suite["rows"]) >= 5
        for row in suite["rows"]:
            n = row["n"]
            assert row["table_cells"] == n * (n + 1) // 2
            assert row["median_ms"] >= 0
            assert row["peak_mem_kb"] >= 0


def test_t23_jflap_reference_cross_check_all_match_and_yield() -> None:
    """Mọi trường hợp tham chiếu trên 2 CFG đều match=True và parse tree yield khớp chuỗi."""
    jflap = benchmark_t23.run_jflap_cross_check()

    for key in ("cfg_1", "cfg_2"):
        group = jflap[key]
        assert group["total"] == 10
        assert group["matched"] == 10
        assert group["cnf_isomorphic"] is True

        for case in group["cases"]:
            assert case["match"] is True
            if case["app_accepted"]:
                assert case["parse_tree_built"] is True
                assert case["parse_tree_yield"] == case["word"]
            else:
                assert case["parse_tree_built"] is False


def test_t23_svg_and_csv_generation(tmp_path: Path) -> None:
    """Các biểu đồ SVG và file dữ liệu đầu ra phải được sinh thành công và hợp lệ."""
    cnf_rows = benchmark_t23.benchmark_cnf_conversion(warmup=0, runs=1)
    cyk_data = benchmark_t23.benchmark_cyk_scaling(warmup=0, runs=1)

    svg_cnf = tmp_path / "cnf.svg"
    svg_time = tmp_path / "time.svg"
    svg_mem = tmp_path / "mem.svg"

    benchmark_t23._svg_bar_chart_cnf(cnf_rows, svg_cnf)
    benchmark_t23._svg_line_chart_cyk(cyk_data, "median_ms", "Time", "ms", svg_time)
    benchmark_t23._svg_line_chart_cyk(cyk_data, "peak_mem_kb", "Mem", "KB", svg_mem)

    for svg_file in (svg_cnf, svg_time, svg_mem):
        content = svg_file.read_text(encoding="utf-8")
        assert "<svg" in content and "</svg>" in content

    # Kiểm tra các file dữ liệu đã bàn giao trong evidence/T23/ đủ cột bắt buộc
    ev_dir = benchmark_t23.EVIDENCE_DIR
    raw_json = json.loads((ev_dir / "t23_raw_data.json").read_text(encoding="utf-8"))
    assert "environment" in raw_json
    assert len(raw_json["cnf_benchmark"]) == 6

    with (ev_dir / "t23_cnf_results.csv").open(encoding="utf-8") as f:
        cnf_csv_rows = list(csv.DictReader(f))
    assert len(cnf_csv_rows) == 6
    assert "rules_before" in cnf_csv_rows[0] and "rules_after" in cnf_csv_rows[0]

    with (ev_dir / "t23_cyk_results.csv").open(encoding="utf-8") as f:
        cyk_csv_rows = list(csv.DictReader(f))
    assert len(cyk_csv_rows) >= 20
    assert "table_cells" in cyk_csv_rows[0] and "median_ms" in cyk_csv_rows[0]
