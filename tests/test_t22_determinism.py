"""T22 - Kiểm thử tính xác định và tính bất biến của Grammar."""

import json
import os
from pathlib import Path
import subprocess
import sys
from typing import Any

import pytest

from app.algorithms.cnf import (
    binarize,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    run_cnf_pipeline_with_trace,
    validateCNF,
)
from app.algorithms.cyk import (
    build_parse_tree,
    run_cyk_word,
)
from app.models.grammar import Grammar
from app.services.parser import parseGrammar


ROOT_DIR = Path(__file__).resolve().parents[1]

REPEAT_COUNT = 10

HASH_SEEDS = (0, 1, 42, 123, 999)

CFG_TEXT = (
    "S -> a S b | A\n"
    "A -> B | ε\n"
    "B -> id\n"
    "C -> C\n"
    "D -> d"
)

AMBIGUOUS_CFG = "S -> SS | a"

AMBIGUOUS_WORD = "aaaa"


@pytest.fixture()
def source_grammar() -> Grammar:
    """Tạo Grammar độc lập cho mỗi test."""
    return parse_grammar(CFG_TEXT)


def parse_grammar(text: str) -> Grammar:
    """Phân tích CFG hợp lệ."""
    result = parseGrammar(text)

    assert result.success, result.to_dict()
    assert result.grammar is not None

    return result.grammar


def convert_to_cnf(grammar: Grammar) -> Grammar:
    """Chạy pipeline CNF và xác nhận đầu ra hợp lệ."""
    result = run_cnf_pipeline_with_trace(grammar)

    assert result.success, result.errors
    assert result.is_cnf
    assert result.output_grammar is not None

    assert validateCNF(result.output_grammar).is_cnf

    return result.output_grammar


def build_snapshot(
    grammar_text: str,
    word: str,
) -> dict[str, Any]:
    """Tạo snapshot CNF, CYK và parse tree."""
    original = parse_grammar(grammar_text)
    before = original.to_dict()

    cnf = convert_to_cnf(original)
    cnf_before = cnf.to_dict()

    cyk = run_cyk_word(cnf, word)
    tree = build_parse_tree(cyk)

    assert original.to_dict() == before
    assert cnf.to_dict() == cnf_before

    return {
        "cnf": cnf.to_dict(),
        "cyk": cyk.to_dict(),
        "parse_tree": (
            tree.to_dict()
            if tree is not None
            else None
        ),
    }


def run_snapshot_subprocess(
    seed: int,
    grammar_text: str,
    word: str,
) -> dict[str, Any]:
    """Chạy pipeline trong tiến trình Python độc lập."""
    script = """
import json
import sys

from tests.test_t22_determinism import build_snapshot

data = json.loads(sys.stdin.read())

snapshot = build_snapshot(
    data["grammar"],
    data["word"],
)

print(json.dumps(
    snapshot,
    ensure_ascii=True,
    sort_keys=True,
))
"""

    env = os.environ.copy()
    env["PYTHONHASHSEED"] = str(seed)
    env["PYTHONIOENCODING"] = "utf-8"

    payload = json.dumps(
        {
            "grammar": grammar_text,
            "word": word,
        },
        ensure_ascii=True,
    )

    result = subprocess.run(
        [sys.executable, "-c", script],
        input=payload,
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=ROOT_DIR,
        env=env,
        timeout=30,
        check=False,
    )

    assert result.returncode == 0, (
        f"PYTHONHASHSEED={seed}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    return json.loads(result.stdout)


class TestT22Determinism:
    """Kiểm tra tính nhất quán của pipeline."""

    def test_cnf_determinism_T22_26(
        self,
        source_grammar: Grammar,
    ) -> None:
        """T22-26: CNF giống nhau qua nhiều lần chạy."""
        before = source_grammar.to_dict()

        reference = convert_to_cnf(
            source_grammar
        ).to_dict()

        for index in range(REPEAT_COUNT):
            current = convert_to_cnf(
                source_grammar
            ).to_dict()

            assert current == reference, (
                f"CNF changed at run {index + 1}"
            )

            assert source_grammar.to_dict() == before

    def test_cyk_determinism_T22_27(
        self,
        source_grammar: Grammar,
    ) -> None:
        """T22-27: CYK và backpointer nhất quán."""
        cnf = convert_to_cnf(source_grammar)
        before = cnf.to_dict()

        word = "aabb"

        reference_result = run_cyk_word(
            cnf, word
        )

        assert reference_result.accepted

        reference = reference_result.to_dict()

        for index in range(REPEAT_COUNT):
            current = run_cyk_word(cnf, word)

            assert current.to_dict() == reference, (
                f"CYK changed at run {index + 1}"
            )

            assert cnf.to_dict() == before

    def test_parse_tree_determinism_T22_28(
        self,
    ) -> None:
        """T22-28: Chọn cùng cây trong grammar mơ hồ."""
        grammar = parse_grammar(AMBIGUOUS_CFG)
        cnf = convert_to_cnf(grammar)

        result = run_cyk_word(
            cnf, AMBIGUOUS_WORD
        )

        assert result.accepted

        tree = build_parse_tree(result)

        assert tree is not None
        assert tree.alternatives_count > 1
        assert tree.terminal_yield() == list(
            AMBIGUOUS_WORD
        )

        reference = tree.to_dict()

        for index in range(REPEAT_COUNT):
            current_result = run_cyk_word(
                cnf, AMBIGUOUS_WORD
            )

            current_tree = build_parse_tree(
                current_result
            )

            assert current_tree is not None

            assert current_tree.to_dict() == reference, (
                f"Parse tree changed at run {index + 1}"
            )

    def test_cross_process_determinism_T22_29(
        self,
    ) -> None:
        """T22-29: So sánh các tiến trình khác hash seed."""
        scenarios = [
            (CFG_TEXT, "aabb"),
            (CFG_TEXT, "a id b"),
            (AMBIGUOUS_CFG, AMBIGUOUS_WORD),
            (CFG_TEXT, ""),
            (CFG_TEXT, "aab"),
        ]

        for grammar_text, word in scenarios:
            reference = run_snapshot_subprocess(
                HASH_SEEDS[0],
                grammar_text,
                word,
            )

            for seed in HASH_SEEDS[1:]:
                current = run_snapshot_subprocess(
                    seed,
                    grammar_text,
                    word,
                )

                assert current == reference, (
                    "Non-deterministic pipeline output\n"
                    f"Grammar: {grammar_text!r}\n"
                    f"Word: {word!r}\n"
                    f"Reference seed: {HASH_SEEDS[0]}\n"
                    f"Current seed: {seed}"
                )


class TestT22Mutation:
    """Kiểm tra Grammar và kết quả trung gian độc lập."""

    def test_pipeline_no_mutation_T22_30(
        self,
        source_grammar: Grammar,
    ) -> None:
        """T22-30: Không mutation qua toàn bộ pipeline."""
        original = source_grammar
        original_before = original.to_dict()

        stages = [
            ("remove_epsilon", removeEpsilon),
            ("remove_unit", removeUnit),
            ("remove_useless", removeUseless),
            ("replace_terminals", replaceTerminals),
            ("binarize", binarize),
        ]

        current = original

        snapshots: list[
            tuple[Grammar, dict[str, Any]]
        ] = [(original, original_before)]

        for name, transform in stages:
            before = current.to_dict()

            output = transform(current).grammar

            assert output is not current, name

            assert current.to_dict() == before, (
                f"Input mutated by {name}"
            )

            for previous, snapshot in snapshots:
                assert previous.to_dict() == snapshot, (
                    f"Previous grammar mutated by {name}"
                )

            snapshots.append(
                (output, output.to_dict())
            )

            current = output

        cnf = current
        cnf_before = cnf.to_dict()

        assert validateCNF(cnf).is_cnf

        result = run_cyk_word(cnf, "aabb")

        assert result.accepted

        cyk_before = result.to_dict()

        tree = build_parse_tree(result)

        assert tree is not None

        assert tree.terminal_yield() == [
            "a", "a", "b", "b"
        ]

        assert result.to_dict() == cyk_before
        assert cnf.to_dict() == cnf_before

        for previous, snapshot in snapshots:
            assert previous.to_dict() == snapshot

        # Kiểm tra không dùng chung tập mutable.
        cnf.variables.add("X999")
        cnf.terminals.add("z")
        cnf.add_production("X999", ("z",))
        cnf.productions[cnf.start_symbol].add(("z",))

        for previous, snapshot in snapshots[:-1]:
            assert previous.to_dict() == snapshot

        assert original.to_dict() == original_before

        # Kiểm tra cả hàm pipeline tổng.
        pipeline_output = convert_to_cnf(original)

        assert original.to_dict() == original_before
        assert pipeline_output is not original
        assert pipeline_output.to_dict() == cnf_before
