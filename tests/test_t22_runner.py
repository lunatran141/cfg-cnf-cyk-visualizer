"""T22 - Kiểm thử tính chính xác và khả năng xử lý lỗi của Test Runner."""

import json
from pathlib import Path
import subprocess
import sys
from typing import Any
import xml.etree.ElementTree as ET

import pytest

from scripts import run_tests as runner


def make_case(
    status: str = "PASS",
    name: str = "test_sample",
    module: str = "Parser",
    engine: str = "Python",
) -> dict[str, Any]:
    """Tạo dữ liệu kết quả kiểm thử."""
    return {
        "engine": engine,
        "module": module,
        "source": "tests/test_sample.py",
        "classname": "TestSample",
        "name": name,
        "status": status,
        "duration_seconds": 0.01,
        "message": "",
        "details": "",
    }


def make_execution(
    exit_code: int = 0,
    error: str = "",
) -> dict[str, Any]:
    """Tạo dữ liệu kết quả subprocess."""
    return {
        "command": ["python", "-m", "pytest"],
        "exit_code": exit_code,
        "duration_seconds": 0.1,
        "error": error,
        "stdout_file": "",
        "stderr_file": "",
    }


def write_xml(
    path: Path,
    content: str,
) -> Path:
    """Tạo JUnit XML phục vụ kiểm thử."""
    path.write_text(
        content,
        encoding="utf-8",
    )

    return path


class TestT22ModuleClassification:
    """Kiểm thử phân loại module."""

    @pytest.mark.parametrize(
        "source,expected",
        [
            (
                "tests/test_parser.py",
                "Parser",
            ),
            (
                "tests/test_remove_useless.py",
                "CNF",
            ),
            (
                "tests/test_cyk_core.py",
                "CYK",
            ),
            (
                "tests/test_parse_tree.py",
                "Parse Tree",
            ),
            (
                "tests/test_cyk_table_view.cjs",
                "UI / JavaScript",
            ),
            (
                "tests/test_t21_integration.py",
                "Integration",
            ),
            (
                "tests/test_t22_matrix.py",
                "T22 Test Matrix",
            ),
            (
                "tests/test_t22_determinism.py",
                "T22 Determinism / Mutation",
            ),
        ],
        ids=[
            "R01-parser",
            "R02-cnf",
            "R03-cyk",
            "R04-parse-tree",
            "R05-javascript",
            "R06-integration",
            "R07-t22-matrix",
            "R08-determinism",
        ],
    )
    def test_classify_module(
        self,
        source: str,
        expected: str,
    ) -> None:
        assert runner.classify_module(
            source
        ) == expected


class TestT22JUnitParser:
    """Kiểm thử đọc báo cáo JUnit XML."""

    @pytest.mark.parametrize(
        "content,expected",
        [
            ("", "PASS"),
            (
                '<failure message="Assertion failed">'
                'Expected true</failure>',
                "FAIL",
            ),
            (
                '<error message="Setup error">'
                'RuntimeError</error>',
                "ERROR",
            ),
            (
                '<skipped message="Not available"/>',
                "SKIP",
            ),
        ],
        ids=[
            "R09-pass",
            "R10-fail",
            "R11-error",
            "R12-skip",
        ],
    )
    def test_read_status(
        self,
        tmp_path: Path,
        content: str,
        expected: str,
    ) -> None:
        xml = write_xml(
            tmp_path / "report.xml",
            (
                "<testsuite>"
                '<testcase name="test_example" '
                'classname="tests.test_parser" '
                'time="0.25">'
                f"{content}"
                "</testcase>"
                "</testsuite>"
            ),
        )

        cases = runner.parse_junit(
            xml,
            "Python",
        )

        assert len(cases) == 1

        case = cases[0]

        assert case["status"] == expected
        assert case["module"] == "Parser"
        assert case["duration_seconds"] == 0.25
        assert case["name"] == "test_example"

        if expected != "PASS":
            assert case["message"]

    def test_node_failure_attribute_R13(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "node.xml",
            (
                "<testsuite>"
                '<testcase name="JS failure" '
                'time="0.1" '
                'failure="Assertion failed"/>'
                "</testsuite>"
            ),
        )

        cases = runner.parse_junit(
            xml,
            "JavaScript",
            "tests/test_sample.cjs",
        )

        assert cases[0]["status"] == "FAIL"
        assert cases[0]["engine"] == "JavaScript"
        assert cases[0]["module"] == "UI / JavaScript"

    def test_invalid_xml_R14(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "invalid.xml",
            "<testsuite><testcase>",
        )

        with pytest.raises(ET.ParseError):
            runner.parse_junit(
                xml,
                "Python",
            )

    def test_empty_xml_R15(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "empty.xml",
            "<testsuite/>",
        )

        with pytest.raises(
            ValueError,
            match="No test cases",
        ):
            runner.parse_junit(
                xml,
                "Python",
            )


class TestT22SuiteExecution:
    """Kiểm tra runner không che giấu lỗi."""

    def test_successful_suite_R16(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "pass.xml",
            (
                "<testsuite>"
                '<testcase name="test_ok"/>'
                "</testsuite>"
            ),
        )

        result = runner.finalize_suite(
            make_execution(),
            xml,
            "Python",
            "pytest",
        )

        assert result["status"] == "PASS"
        assert result["counts"]["passed"] == 1
        assert result["errors"] == []

    def test_failed_test_with_zero_exit_R17(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "fail.xml",
            (
                "<testsuite>"
                '<testcase name="test_fail">'
                '<failure message="Assertion failed"/>'
                "</testcase>"
                "</testsuite>"
            ),
        )

        result = runner.finalize_suite(
            make_execution(exit_code=0),
            xml,
            "Python",
            "pytest",
        )

        assert result["status"] == "FAIL"
        assert result["counts"]["failed"] == 1

    def test_nonzero_exit_with_passed_xml_R18(
        self,
        tmp_path: Path,
    ) -> None:
        xml = write_xml(
            tmp_path / "pass.xml",
            (
                "<testsuite>"
                '<testcase name="test_ok"/>'
                "</testsuite>"
            ),
        )

        result = runner.finalize_suite(
            make_execution(exit_code=2),
            xml,
            "Python",
            "pytest",
        )

        assert result["status"] == "FAIL"

        assert any(
            "exit code: 2" in error
            for error in result["errors"]
        )

    def test_missing_report_R19(
        self,
        tmp_path: Path,
    ) -> None:
        result = runner.finalize_suite(
            make_execution(),
            tmp_path / "missing.xml",
            "Python",
            "pytest",
        )

        assert result["status"] == "FAIL"
        assert result["counts"]["total"] == 0

        assert (
            "JUnit XML report is missing"
            in result["errors"]
        )


class TestT22RunnerEnvironment:
    """Kiểm tra các lỗi môi trường và subprocess."""

    def test_missing_node_R20(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.setattr(
            runner.shutil,
            "which",
            lambda _: None,
        )

        results = runner.run_javascript(
            tmp_path,
            timeout=5,
        )

        assert len(results) == 1
        assert results[0]["status"] == "FAIL"

        assert (
            results[0]["execution"]["exit_code"]
            == 127
        )

        assert (
            "Node.js executable not found"
            in results[0]["errors"]
        )

    def test_process_timeout_R21(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        def timeout_process(
            *args: Any,
            **kwargs: Any,
        ) -> None:
            raise subprocess.TimeoutExpired(
                cmd=args[0],
                timeout=1,
                output=b"partial output",
                stderr=b"partial error",
            )

        monkeypatch.setattr(
            runner.subprocess,
            "run",
            timeout_process,
        )

        result = runner.run_command(
            [sys.executable, "-c", "pass"],
            tmp_path,
            "timeout",
            timeout=1,
        )

        assert result["exit_code"] == 124
        assert "Timeout" in result["error"]

        assert Path(
            result["stdout_file"]
        ).read_bytes() == b"partial output"

        assert Path(
            result["stderr_file"]
        ).read_bytes() == b"partial error"

    def test_missing_executable_R22(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        def missing_process(
            *args: Any,
            **kwargs: Any,
        ) -> None:
            raise FileNotFoundError(
                "Executable not found"
            )

        monkeypatch.setattr(
            runner.subprocess,
            "run",
            missing_process,
        )

        result = runner.run_command(
            ["missing-executable"],
            tmp_path,
            "missing",
            timeout=5,
        )

        assert result["exit_code"] == 127
        assert "Executable not found" in result["error"]


class TestT22RunnerReport:
    """Kiểm tra thống kê và tạo báo cáo."""

    def test_result_counts_R23(self) -> None:
        cases = [
            make_case("PASS", name="test_1"),
            make_case("PASS", name="test_2"),
            make_case("FAIL", name="test_3"),
            make_case("ERROR", name="test_4"),
            make_case("SKIP", name="test_5"),
        ]

        assert runner.count_results(cases) == {
            "total": 5,
            "passed": 2,
            "failed": 1,
            "errors": 1,
            "skipped": 1,
        }

    def test_write_reports_R24(
        self,
        tmp_path: Path,
    ) -> None:
        case = make_case(
            "FAIL",
            name="test_failed",
            module="T22 Runner",
        )

        case["message"] = "Expected true"

        counts = runner.count_results([case])

        report = {
            "task": "T22",
            "generated_at": "2026-12-12T00:00:00Z",
            "environment": {
                "python": "3.11.9"
            },
            "status": "FAIL",
            "runs": [
                {
                    "run": 1,
                    "status": "FAIL",
                    "duration_seconds": 0.1,
                    "by_engine": {
                        "Python": counts
                    },
                    "by_module": {
                        "T22 Runner": counts
                    },
                    "suites": [
                        {
                            "label": "pytest",
                            "status": "FAIL",
                            "execution": make_execution(
                                exit_code=1
                            ),
                            "errors": [
                                "Process exit code: 1"
                            ],
                            "cases": [case],
                        }
                    ],
                }
            ],
        }

        runner.write_reports(
            report,
            tmp_path,
        )

        json_path = (
            tmp_path / "test-report.json"
        )

        markdown_path = (
            tmp_path / "test-report.md"
        )

        assert json_path.is_file()
        assert markdown_path.is_file()

        saved = json.loads(
            json_path.read_text(
                encoding="utf-8"
            )
        )

        assert saved == report

        text = markdown_path.read_text(
            encoding="utf-8"
        )

        assert "FAIL" in text
        assert "test_failed" in text
        assert "Expected true" in text
        assert "Process exit code: 1" in text

    def test_run_all_propagates_failure_R25(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        python_case = make_case("PASS")

        js_case = make_case(
            "FAIL",
            engine="JavaScript",
            module="UI / JavaScript",
        )

        def fake_python(
            directory: Path,
            timeout: int,
        ) -> dict[str, Any]:
            return {
                "engine": "Python",
                "label": "pytest",
                "status": "PASS",
                "cases": [python_case],
            }

        def fake_javascript(
            directory: Path,
            timeout: int,
        ) -> list[dict[str, Any]]:
            return [
                {
                    "engine": "JavaScript",
                    "label": "node",
                    "status": "FAIL",
                    "cases": [js_case],
                }
            ]

        monkeypatch.setattr(
            runner,
            "run_python",
            fake_python,
        )

        monkeypatch.setattr(
            runner,
            "run_javascript",
            fake_javascript,
        )

        result = runner.run_all(
            tmp_path / "run-01",
            timeout=10,
            run_number=1,
        )

        assert result["status"] == "FAIL"

        assert (
            result["by_engine"]["Python"]["passed"]
            == 1
        )

        assert (
            result["by_engine"]["JavaScript"]["failed"]
            == 1
        )
