"""T22 - Test runner tổng cho Python và JavaScript."""

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time
from typing import Any
from uuid import uuid4
import xml.etree.ElementTree as ET


ROOT_DIR = Path(__file__).resolve().parents[1]

DEFAULT_OUTPUT = ROOT_DIR / "reports" / "t22"

STATUSES = ("PASS", "FAIL", "ERROR", "SKIP")


def classify_module(source: str) -> str:
    """Phân loại test theo module phụ trách."""
    name = source.lower()

    if "t22_determinism" in name:
        return "T22 Determinism / Mutation"

    if "t22_matrix" in name:
        return "T22 Test Matrix"

    if "t22_runner" in name:
        return "T22 Runner"

    if any(item in name for item in (
        ".cjs",
        "_ui",
        "app_requests",
        "table_view",
        "tree_view",
    )):
        return "UI / JavaScript"

    if "integration" in name:
        return "Integration"

    if "parse_tree" in name:
        return "Parse Tree"

    if "cyk" in name:
        return "CYK"

    if any(item in name for item in (
        "cnf",
        "remove_epsilon",
        "remove_useless",
        "remove_unit",
        "binarize",
    )):
        return "CNF"

    if any(item in name for item in (
        "parser",
        "tokenizer",
        "normalizer",
    )):
        return "Parser"

    if "test_app" in name:
        return "API / Application"

    return "Other"


def count_results(
    cases: list[dict[str, Any]],
) -> dict[str, int]:
    """Thống kê trạng thái từng ca kiểm thử."""
    counts = Counter(
        case["status"] for case in cases
    )

    return {
        "total": len(cases),
        "passed": counts["PASS"],
        "failed": counts["FAIL"],
        "errors": counts["ERROR"],
        "skipped": counts["SKIP"],
    }


def parse_junit(
    path: Path,
    engine: str,
    source_hint: str = "",
) -> list[dict[str, Any]]:
    """Đọc kết quả JUnit XML của Pytest hoặc Node.js."""
    root = ET.parse(path).getroot()
    cases = []

    if root.tag not in ("testsuite", "testsuites"):
        raise ValueError("Invalid JUnit root element")

    for element in root.iter("testcase"):
        name = element.get("name", "")
        classname = element.get("classname", "")

        source = (
            source_hint
            or element.get("file")
            or classname
            or name
        )

        status = "PASS"
        message = ""
        details = ""

        for tag, candidate in (
            ("error", "ERROR"),
            ("failure", "FAIL"),
            ("skipped", "SKIP"),
        ):
            child = element.find(tag)

            if child is not None:
                status = candidate

                message = child.get(
                    "message", ""
                )

                details = "".join(
                    child.itertext()
                ).strip()

                break

        if (
            status == "PASS"
            and element.get("failure") is not None
        ):
            status = "FAIL"
            message = element.get("failure", "")

        cases.append({
            "engine": engine,
            "module": classify_module(source),
            "source": source,
            "classname": classname,
            "name": name,
            "status": status,
            "duration_seconds": float(
                element.get("time", "0") or "0"
            ),
            "message": message,
            "details": details,
        })

    if not cases:
        raise ValueError(
            "No test cases found in JUnit report"
        )

    return cases


def run_command(
    command: list[str],
    directory: Path,
    label: str,
    timeout: int,
) -> dict[str, Any]:
    """Chạy subprocess và lưu đầy đủ stdout, stderr."""
    env = os.environ.copy()

    env["PYTHONIOENCODING"] = "utf-8"
    env["PYTHONUTF8"] = "1"
    env["NO_COLOR"] = "1"

    started = time.perf_counter()

    stdout = b""
    stderr = b""
    error = ""
    exit_code = 1

    try:
        result = subprocess.run(
            command,
            cwd=ROOT_DIR,
            env=env,
            capture_output=True,
            timeout=timeout,
            check=False,
        )

        stdout = result.stdout
        stderr = result.stderr
        exit_code = result.returncode

    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or b""
        stderr = exc.stderr or b""
        error = f"Timeout after {timeout} seconds"
        exit_code = 124

    except OSError as exc:
        error = str(exc)
        exit_code = 127

    elapsed = time.perf_counter() - started

    stdout_path = directory / f"{label}.stdout.log"
    stderr_path = directory / f"{label}.stderr.log"

    stdout_path.write_bytes(stdout)
    stderr_path.write_bytes(stderr)

    return {
        "command": command,
        "exit_code": exit_code,
        "duration_seconds": round(elapsed, 6),
        "error": error,
        "stdout_file": str(stdout_path),
        "stderr_file": str(stderr_path),
    }


def finalize_suite(
    execution: dict[str, Any],
    xml_path: Path,
    engine: str,
    label: str,
    source_hint: str = "",
) -> dict[str, Any]:
    """Đọc kết quả và xác định trạng thái của bộ test."""
    errors = []

    if execution["error"]:
        errors.append(execution["error"])

    if execution["exit_code"] != 0:
        errors.append(
            f"Process exit code: {execution['exit_code']}"
        )

    cases = []

    if not xml_path.is_file():
        errors.append("JUnit XML report is missing")

    else:
        try:
            cases = parse_junit(
                xml_path,
                engine,
                source_hint,
            )

        except (
            ET.ParseError,
            OSError,
            ValueError,
        ) as exc:
            errors.append(
                f"Invalid JUnit report: {exc}"
            )

    counts = count_results(cases)

    # Không đánh dấu PASS nếu thiếu hoặc bỏ qua test.
    passed = (
        not errors
        and counts["total"] > 0
        and counts["failed"] == 0
        and counts["errors"] == 0
        and counts["skipped"] == 0
    )

    return {
        "engine": engine,
        "label": label,
        "status": "PASS" if passed else "FAIL",
        "counts": counts,
        "execution": execution,
        "errors": errors,
        "xml_file": str(xml_path),
        "cases": cases,
    }


def run_python(
    directory: Path,
    timeout: int,
) -> dict[str, Any]:
    """Chạy toàn bộ Python tests."""
    xml_path = directory / "python.junit.xml"

    command = [
        sys.executable,
        "-m",
        "pytest",
        "tests",
        "-q",
        f"--junitxml={xml_path}",
        "-o",
        "junit_family=xunit1",
    ]

    print("\nRunning Python tests...", flush=True)

    execution = run_command(
        command,
        directory,
        "python",
        timeout,
    )

    return finalize_suite(
        execution,
        xml_path,
        "Python",
        "pytest",
    )


def run_javascript(
    directory: Path,
    timeout: int,
) -> list[dict[str, Any]]:
    """Chạy tất cả JavaScript test files."""
    node = shutil.which("node")

    files = sorted(
        (ROOT_DIR / "tests").rglob("*.cjs")
    )

    if node is None or not files:
        error = (
            "Node.js executable not found"
            if node is None
            else "No JavaScript tests found"
        )

        return [{
            "engine": "JavaScript",
            "label": "node",
            "status": "FAIL",
            "counts": count_results([]),
            "execution": {
                "command": [],
                "exit_code": 127,
                "duration_seconds": 0,
                "error": error,
            },
            "errors": [error],
            "xml_file": "",
            "cases": [],
        }]

    suites = []

    for index, path in enumerate(files, start=1):
        source = path.relative_to(
            ROOT_DIR
        ).as_posix()

        label = f"node-{index:02d}-{path.stem}"

        xml_path = directory / (
            f"{label}.junit.xml"
        )

        command = [
            node,
            "--test",
            "--test-reporter=junit",
            str(path),
        ]

        print(
            f"Running JavaScript: {source}",
            flush=True,
        )

        execution = run_command(
            command,
            directory,
            label,
            timeout,
        )

        stdout_path = Path(
            execution["stdout_file"]
        )

        xml_path.write_bytes(
            stdout_path.read_bytes()
        )

        suites.append(
            finalize_suite(
                execution,
                xml_path,
                "JavaScript",
                source,
                source,
            )
        )

    return suites


def get_version(command: list[str]) -> str:
    """Đọc thông tin phiên bản môi trường."""
    try:
        result = subprocess.run(
            command,
            cwd=ROOT_DIR,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
            check=False,
        )

        if result.returncode == 0:
            return result.stdout.strip()

    except (
        OSError,
        subprocess.TimeoutExpired,
    ):
        pass

    return "Unavailable"


def environment_info() -> dict[str, Any]:
    """Ghi thông tin môi trường để tái lập test."""
    node = shutil.which("node")

    return {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "python_executable": sys.executable,
        "pytest": get_version([
            sys.executable,
            "-m",
            "pytest",
            "--version",
        ]),
        "node": (
            get_version([node, "--version"])
            if node
            else "Unavailable"
        ),
        "git_commit": get_version([
            "git", "rev-parse", "HEAD"
        ]),
        "git_branch": get_version([
            "git", "branch", "--show-current"
        ]),
        "git_working_tree": get_version([
            "git", "status", "--porcelain"
        ]),
        "working_directory": str(ROOT_DIR),
        "python_hash_seed": os.environ.get(
            "PYTHONHASHSEED", "default"
        ),
    }


def group_results(
    cases: list[dict[str, Any]],
    field: str,
) -> dict[str, Any]:
    """Thống kê kết quả theo engine hoặc module."""
    groups: dict[
        str, list[dict[str, Any]]
    ] = {}

    for case in cases:
        key = case[field]

        groups.setdefault(
            key, []
        ).append(case)

    return {
        key: count_results(groups[key])
        for key in sorted(groups)
    }


def run_all(
    directory: Path,
    timeout: int,
    run_number: int,
) -> dict[str, Any]:
    """Điều phối một lượt kiểm thử đầy đủ."""
    directory.mkdir(
        parents=True,
        exist_ok=False,
    )

    started = time.perf_counter()

    suites = [
        run_python(directory, timeout)
    ]

    suites.extend(
        run_javascript(directory, timeout)
    )

    cases = [
        case
        for suite in suites
        for case in suite["cases"]
    ]

    passed = all(
        suite["status"] == "PASS"
        for suite in suites
    )

    return {
        "run": run_number,
        "status": "PASS" if passed else "FAIL",
        "duration_seconds": round(
            time.perf_counter() - started, 6
        ),
        "by_engine": group_results(
            cases, "engine"
        ),
        "by_module": group_results(
            cases, "module"
        ),
        "suites": suites,
    }


def escape_markdown(value: Any) -> str:
    """Chuẩn hóa nội dung trong bảng Markdown."""
    return (
        str(value)
        .replace("|", "\\|")
        .replace("\r", "")
        .replace("\n", " ")
    )


def markdown_report(
    report: dict[str, Any],
) -> str:
    """Tạo báo cáo Markdown từ dữ liệu kết quả."""
    lines = [
        "# T22 - Test Runner Report",
        "",
        f"- Status: **{report['status']}**",
        f"- Generated: {report['generated_at']}",
        f"- Runs: {len(report['runs'])}",
        "",
        "## Environment",
        "",
        "| Property | Value |",
        "|---|---|",
    ]

    for key, value in report["environment"].items():
        lines.append(
            f"| {key} | {escape_markdown(value)} |"
        )

    for run in report["runs"]:
        lines.extend([
            "",
            f"## Run {run['run']} - {run['status']}",
            "",
            (
                "- Duration: "
                f"{run['duration_seconds']:.3f}s"
            ),
            "",
            "### Engine summary",
            "",
            "| Engine | Total | PASS | FAIL | ERROR | SKIP |",
            "|---|---:|---:|---:|---:|---:|",
        ])

        for engine, counts in run["by_engine"].items():
            lines.append(
                f"| {engine} "
                f"| {counts['total']} "
                f"| {counts['passed']} "
                f"| {counts['failed']} "
                f"| {counts['errors']} "
                f"| {counts['skipped']} |"
            )

        lines.extend([
            "",
            "### Module summary",
            "",
            "| Module | Total | PASS | FAIL | ERROR | SKIP |",
            "|---|---:|---:|---:|---:|---:|",
        ])

        for module, counts in run["by_module"].items():
            lines.append(
                f"| {module} "
                f"| {counts['total']} "
                f"| {counts['passed']} "
                f"| {counts['failed']} "
                f"| {counts['errors']} "
                f"| {counts['skipped']} |"
            )

        lines.extend([
            "",
            "### Suite execution",
            "",
            "| Suite | Status | Exit code | Duration |",
            "|---|---|---:|---:|",
        ])

        for suite in run["suites"]:
            execution = suite["execution"]

            lines.append(
                f"| {escape_markdown(suite['label'])} "
                f"| {suite['status']} "
                f"| {execution['exit_code']} "
                f"| {execution['duration_seconds']:.3f}s |"
            )

        lines.extend([
            "",
            "### T22 test details",
            "",
            "| Test | Status | Duration |",
            "|---|---|---:|",
        ])

        for suite in run["suites"]:
            for case in suite["cases"]:
                if case["module"].startswith("T22"):
                    lines.append(
                        f"| {escape_markdown(case['name'])} "
                        f"| {case['status']} "
                        f"| {case['duration_seconds']:.6f}s |"
                    )

        lines.extend([
            "",
            "### Errors and non-passing tests",
            "",
        ])

        has_errors = False

        for suite in run["suites"]:
            for error in suite["errors"]:
                has_errors = True

                lines.append(
                    f"- {suite['label']}: "
                    f"{escape_markdown(error)}"
                )

            for case in suite["cases"]:
                if case["status"] != "PASS":
                    has_errors = True

                    lines.append(
                        f"- [{case['status']}] "
                        f"{escape_markdown(case['source'])} "
                        f":: {escape_markdown(case['name'])} "
                        f"- {escape_markdown(case['message'])}"
                    )

        if not has_errors:
            lines.append(
                "No failed, errored or skipped tests."
            )

    lines.extend([
        "",
        "## Notes",
        "",
        "- JSON contains all individual test results.",
        "- XML and logs preserve raw test evidence.",
        "- Python tests may invoke JavaScript tests internally.",
        "- Engine counts are reported separately.",
        "- Repeated runs are not independent unique test cases.",
        "",
    ])

    return "\n".join(lines)


def write_reports(
    report: dict[str, Any],
    directory: Path,
) -> None:
    """Ghi báo cáo JSON và Markdown."""
    json_path = directory / "test-report.json"
    markdown_path = directory / "test-report.md"

    json_path.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )

    markdown_path.write_text(
        markdown_report(report),
        encoding="utf-8",
    )


def print_summary(
    run: dict[str, Any],
) -> None:
    """Hiển thị kết quả kiểm thử trên Terminal."""
    print(
        f"\nRUN {run['run']} - {run['status']}"
    )

    print("-" * 72)

    for engine, counts in run["by_engine"].items():
        print(
            f"{engine:12} "
            f"TOTAL={counts['total']} "
            f"PASS={counts['passed']} "
            f"FAIL={counts['failed']} "
            f"ERROR={counts['errors']} "
            f"SKIP={counts['skipped']}"
        )

    print("-" * 72)

    for module, counts in run["by_module"].items():
        print(
            f"{module:30} "
            f"PASS={counts['passed']} "
            f"FAIL={counts['failed']} "
            f"ERROR={counts['errors']} "
            f"SKIP={counts['skipped']}"
        )

    for suite in run["suites"]:
        if suite["status"] != "PASS":
            print(f"\n[FAIL] {suite['label']}")

            for error in suite["errors"]:
                print(f"  {error}")

            for case in suite["cases"]:
                if case["status"] != "PASS":
                    print(
                        f"  [{case['status']}] "
                        f"{case['name']}: "
                        f"{case['message']}"
                    )

            print(
                "  Logs:",
                suite["execution"].get(
                    "stdout_file", ""
                ),
                suite["execution"].get(
                    "stderr_file", ""
                ),
            )

    print(
        f"\nDuration: "
        f"{run['duration_seconds']:.3f}s"
    )


def main() -> int:
    """Điểm vào của Test Runner."""
    parser = argparse.ArgumentParser(
        description="T22 CFG-CNF-CYK Test Runner"
    )

    parser.add_argument(
        "--repeat",
        type=int,
        default=1,
        help="Number of full test runs",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=600,
        help="Timeout per test process in seconds",
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Directory for test reports",
    )

    args = parser.parse_args()

    if args.repeat < 1:
        parser.error("--repeat must be at least 1")

    if args.timeout < 1:
        parser.error("--timeout must be positive")

    timestamp = datetime.now(
        timezone.utc
    ).strftime("%Y%m%d-%H%M%S")

    run_id = (
        f"{timestamp}-{uuid4().hex[:8]}"
    )

    directory = (
        args.output_dir.resolve() / run_id
    )

    directory.mkdir(
        parents=True,
        exist_ok=False,
    )

    report = {
        "task": "T22",
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "environment": environment_info(),
        "runs": [],
        "status": "PASS",
    }

    print("=" * 72)
    print("CFG-CNF-CYK - T22 TEST RUNNER")
    print("=" * 72)

    print(
        "Python:",
        report["environment"]["python"],
    )

    print(
        "Node.js:",
        report["environment"]["node"],
    )

    print(
        "Git commit:",
        report["environment"]["git_commit"],
    )

    for number in range(
        1, args.repeat + 1
    ):
        run = run_all(
            directory / f"run-{number:02d}",
            args.timeout,
            number,
        )

        report["runs"].append(run)

        if run["status"] != "PASS":
            report["status"] = "FAIL"

        print_summary(run)

        # Lưu báo cáo sau mỗi lượt chạy.
        write_reports(report, directory)

    print("\n" + "=" * 72)
    print("FINAL RESULT:", report["status"])
    print("Reports:", directory)
    print("=" * 72)

    return (
        0 if report["status"] == "PASS"
        else 1
    )


if __name__ == "__main__":
    raise SystemExit(main())
