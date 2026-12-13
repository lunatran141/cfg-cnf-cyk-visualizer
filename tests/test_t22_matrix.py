"""T22 - Kiểm thử tổng hợp Parser, CNF, CYK và API."""

import json
from pathlib import Path
from typing import Any

import pytest

from app import create_app
from app.algorithms.cnf import (
    find_generating_variables,
    find_reachable_symbols,
    is_unit_production,
    run_cnf_pipeline_with_trace,
    validateCNF,
)
from app.algorithms.cyk import (
    build_parse_tree,
    run_cyk_word,
)
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


FIXTURE_PATH = (
    Path(__file__).resolve().parent
    / "fixtures"
    / "t22_cases.json"
)


def load_cases(module: str) -> list[dict[str, Any]]:
    """Đọc các ca kiểm thử thuộc một module."""
    cases = json.loads(
        FIXTURE_PATH.read_text(encoding="utf-8")
    )

    return [
        case for case in cases
        if case["module"] == module
    ]


def case_id(case: dict[str, Any]) -> str:
    """Trả về mã định danh của ca kiểm thử."""
    return case["id"]


@pytest.fixture()
def client():
    """Tạo Flask test client độc lập."""
    return create_app(
        {"TESTING": True}
    ).test_client()


def parse_valid_grammar(
    case: dict[str, Any],
) -> Grammar:
    """Parse CFG và kiểm tra kết quả hợp lệ."""
    result = parseGrammar(
        case["grammar"],
        start_symbol=case.get("start_symbol"),
    )

    assert result.success, result.to_dict()
    assert result.grammar is not None

    return result.grammar


def convert_to_cnf(grammar: Grammar) -> Grammar:
    """Chạy pipeline CNF hiện có của dự án."""
    result = run_cnf_pipeline_with_trace(grammar)

    assert result.success, result.errors
    assert result.is_cnf
    assert result.output_grammar is not None

    output = result.output_grammar

    assert validateCNF(output).is_cnf

    return output


def assert_expected_grammar(
    grammar: Grammar,
    expected: dict[str, Any],
) -> None:
    """Đối chiếu các thuộc tính Grammar được yêu cầu."""
    if "variables" in expected:
        assert grammar.variables == set(
            expected["variables"]
        )

    if "terminals" in expected:
        assert grammar.terminals == set(
            expected["terminals"]
        )

    if "production_count" in expected:
        assert grammar.production_count() == (
            expected["production_count"]
        )


def assert_cnf_invariants(grammar: Grammar) -> None:
    """Kiểm tra các bất biến của CNF."""
    assert validateCNF(grammar).is_cnf

    for lhs, rules in grammar.productions.items():
        for rhs in rules:
            assert not is_unit_production(
                rhs, grammar.variables
            )

            if rhs == EPSILON:
                assert lhs == grammar.start_symbol

            elif len(rhs) == 1:
                assert rhs[0] in grammar.terminals

            elif len(rhs) == 2:
                assert all(
                    symbol in grammar.variables
                    for symbol in rhs
                )

            else:
                pytest.fail(
                    f"Invalid CNF production: {lhs} -> {rhs}"
                )

    reachable_vars, reachable_terms = (
        find_reachable_symbols(grammar)
    )

    assert reachable_vars == grammar.variables
    assert reachable_terms == grammar.terminals

    if grammar.production_count() > 0:
        generating, _ = find_generating_variables(
            grammar
        )

        assert generating == grammar.variables

    else:
        assert grammar.variables == {
            grammar.start_symbol
        }

        assert grammar.terminals == set()


class TestT22ParserMatrix:
    """Ma trận kiểm thử Parser và Diagnostics."""

    @pytest.mark.parametrize(
        "case",
        load_cases("parser"),
        ids=case_id,
    )
    def test_parser(
        self,
        case: dict[str, Any],
    ) -> None:
        expected = case["expected"]

        result = parseGrammar(
            case["grammar"],
            start_symbol=case.get("start_symbol"),
        )

        assert result.success is expected["success"]

        if expected["success"]:
            assert result.grammar is not None
            assert result.errors == []

            assert_expected_grammar(
                result.grammar,
                expected,
            )

        else:
            assert result.errors

            codes = {
                error["code"]
                for error in result.to_dict()["errors"]
            }

            assert expected["error_code"] in codes


class TestT22CNFMatrix:
    """Ma trận kiểm thử pipeline chuyển đổi CNF."""

    @pytest.mark.parametrize(
        "case",
        load_cases("cnf"),
        ids=case_id,
    )
    def test_cnf(
        self,
        case: dict[str, Any],
    ) -> None:
        expected = case["expected"]

        original = parse_valid_grammar(case)
        before = original.to_dict()

        output = convert_to_cnf(original)

        assert_cnf_invariants(output)
        assert_expected_grammar(output, expected)

        for word in expected["accepted_words"]:
            result = run_cyk_word(output, word)

            assert result.accepted, (
                f"Expected accepted: {word!r}"
            )

        for word in expected["rejected_words"]:
            result = run_cyk_word(output, word)

            assert not result.accepted, (
                f"Expected rejected: {word!r}"
            )

        if expected.get("unchanged"):
            assert output.to_dict() == before

        assert original.to_dict() == before


class TestT22CYKMatrix:
    """Ma trận kiểm thử CYK và cây phân tích."""

    @pytest.mark.parametrize(
        "case",
        load_cases("cyk"),
        ids=case_id,
    )
    def test_cyk(
        self,
        case: dict[str, Any],
    ) -> None:
        expected = case["expected"]

        original = parse_valid_grammar(case)
        before = original.to_dict()

        output = convert_to_cnf(original)
        cnf_before = output.to_dict()

        result = run_cyk_word(
            output,
            case["word"],
        )

        assert result.accepted is expected["accepted"]

        tree = build_parse_tree(result)

        if expected["accepted"]:
            assert tree is not None
            assert tree.symbol == output.start_symbol

            if "tokens" in expected:
                assert tree.terminal_yield() == (
                    expected["tokens"]
                )

                assert result.to_dict()["table"]["tokens"] == (
                    expected["tokens"]
                )

        else:
            assert tree is None

        assert original.to_dict() == before
        assert output.to_dict() == cnf_before


class TestT22APIMatrix:
    """Ma trận kiểm thử API và khả năng phục hồi."""

    @pytest.mark.parametrize(
        "case",
        load_cases("api"),
        ids=case_id,
    )
    def test_api(
        self,
        client,
        case: dict[str, Any],
    ) -> None:
        expected = case["expected"]

        payload = {
            "grammar": case["grammar"],
            "start_symbol": case.get(
                "start_symbol", "S"
            ),
            "word": case.get("word", ""),
        }

        if "invalid_grammar" in case:
            invalid_payload = {
                **payload,
                "grammar": case["invalid_grammar"],
            }

            invalid = client.post(
                case["endpoint"],
                json=invalid_payload,
            )

            assert invalid.status_code == 400
            assert invalid.is_json

            invalid_data = invalid.get_json()

            assert invalid_data["success"] is False

            assert invalid_data["errors"][0]["code"] == (
                expected["recovery_error"]
            )

        response = client.post(
            case["endpoint"],
            json=payload,
        )

        assert response.status_code == (
            expected["status_code"]
        )

        assert response.is_json

        data = response.get_json()

        for field in (
            "success",
            "is_cnf",
            "accepted",
        ):
            if field in expected:
                assert data[field] is expected[field]

        if "has_parse_tree" in expected:
            assert (
                data["parse_tree"] is not None
            ) is expected["has_parse_tree"]
