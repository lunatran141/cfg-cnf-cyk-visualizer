"""Bộ kiểm thử toàn diện cho thuật toán CYK, so sánh CFG vs CNF và phân tích biên (T16)."""

from collections.abc import Sequence
import copy
import itertools
import json
import math

import pytest

from app.algorithms.cnf import (
    convert_cfg_text_to_cnf_with_trace,
    run_cnf_pipeline_with_trace,
    validateCNF,
)
from app.algorithms.cyk import (
    CYKResult,
    CYKTable,
    CYKTraceEntry,
    initialize_cyk,
    run_cyk,
    run_cyk_word,
    runCYK,
)
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar
from app.services.tokenizer import tokenize_word


def _parse_valid(text: str, start_symbol: str | None = None) -> Grammar:
    result = parseGrammar(text, start_symbol=start_symbol)
    assert result.success and result.grammar is not None, result.errors
    return result.grammar


def _to_cnf(text: str, start_symbol: str | None = None) -> tuple[Grammar, Grammar]:
    """Trả về cặp (cfg_gốc, cnf_sau_chuyển_đổi) đã qua validateCNF."""
    raw_cfg = _parse_valid(text, start_symbol=start_symbol)
    trace = run_cnf_pipeline_with_trace(raw_cfg)
    assert trace.success is True, trace.errors
    assert trace.is_cnf is True
    assert trace.output_grammar is not None
    assert validateCNF(trace.output_grammar).is_cnf is True
    return raw_cfg, trace.output_grammar


def _classic_cnf() -> Grammar:
    """Văn phạm CNF kinh điển dùng trong ví dụ CYK 'baaba'."""
    return Grammar(
        variables={"S", "A", "B", "C"},
        terminals={"a", "b"},
        productions={
            "S": {("A", "B"), ("B", "C")},
            "A": {("B", "A"), ("a",)},
            "B": {("C", "C"), ("b",)},
            "C": {("A", "B"), ("a",)},
        },
        start_symbol="S",
    )


def _compute_nullable_independent(grammar: Grammar) -> set[str]:
    """Tính tập biến nullable độc lập hoàn toàn với module app.algorithms.cnf."""
    nullable: set[str] = set()
    changed = True
    while changed:
        changed = False
        for lhs, rules in grammar.productions.items():
            if lhs in nullable:
                continue
            for rhs in rules:
                if all(sym in nullable for sym in rhs):
                    nullable.add(lhs)
                    changed = True
                    break
    return nullable


def earley_accepts(grammar: Grammar, tokens: Sequence[str]) -> bool:
    """Bộ nhận diện Earley độc lập chạy trực tiếp trên CFG tổng quát (trước CNF).

    Hỗ trợ luật rỗng ε, chu trình đơn vị, đệ quy trái, văn phạm mơ hồ và
    terminal nhiều ký tự. Dùng làm Test Oracle cho bài toán so sánh CFG vs CNF.
    """
    n = len(tokens)
    nullable = _compute_nullable_independent(grammar)
    aug_start = "__EARLEY_START__"
    while aug_start in grammar.variables or aug_start in grammar.terminals:
        aug_start += "_"

    chart: list[list[tuple[str, tuple[str, ...], int, int]]] = [
        [] for _ in range(n + 1)
    ]
    seen: list[set[tuple[str, tuple[str, ...], int, int]]] = [
        set() for _ in range(n + 1)
    ]

    def _add(col: int, state: tuple[str, tuple[str, ...], int, int]) -> None:
        if state not in seen[col]:
            seen[col].add(state)
            chart[col].append(state)

    _add(0, (aug_start, (grammar.start_symbol,), 0, 0))

    for i in range(n + 1):
        idx = 0
        while idx < len(chart[i]):
            lhs, rhs, dot, origin = chart[i][idx]
            idx += 1

            if dot < len(rhs):
                next_sym = rhs[dot]
                if next_sym in grammar.variables:
                    # Predictor
                    for prod_rhs in grammar.get_productions(next_sym):
                        _add(i, (next_sym, prod_rhs, 0, i))
                    # Aycock-Horspool advancement khi biến kế tiếp là nullable
                    if next_sym in nullable:
                        _add(i, (lhs, rhs, dot + 1, origin))
                else:
                    # Scanner
                    if i < n and tokens[i] == next_sym:
                        _add(i + 1, (lhs, rhs, dot + 1, origin))
            else:
                # Completer
                for p_lhs, p_rhs, p_dot, p_origin in list(chart[origin]):
                    if p_dot < len(p_rhs) and p_rhs[p_dot] == lhs:
                        _add(i, (p_lhs, p_rhs, p_dot + 1, p_origin))

    return (aug_start, (grammar.start_symbol,), 1, 0) in seen[n]


def _assert_cyk_invariants(grammar: Grammar, result: CYKResult) -> None:
    """Kiểm chứng toàn bộ bất biến của bảng DP, membership và trace/backpointer."""
    table = result.table
    n = table.size

    assert isinstance(result, CYKResult)
    assert isinstance(table, CYKTable)
    assert n == len(table.tokens)
    assert len(table.rows) == n
    assert result.start_symbol == grammar.start_symbol
    assert result.membership == ("Accepted" if result.accepted else "Rejected")

    for length in range(1, n + 1):
        assert len(table.rows[length - 1]) == n - length + 1

    if n == 0:
        expected_empty = EPSILON in grammar.get_productions(grammar.start_symbol)
        assert result.accepted is expected_empty
        assert result.trace == {}
        return

    assert result.accepted is (grammar.start_symbol in table.cell(0, n))

    # Mọi biến nằm trong bất kỳ ô nào đều phải có ít nhất 1 trace hợp lệ.
    for length in range(1, n + 1):
        for start in range(0, n - length + 1):
            for var in table.cell(start, length):
                entries = result.traces_for(start, length, var)
                assert len(entries) >= 1
                for entry in entries:
                    assert isinstance(entry, CYKTraceEntry)
                    assert entry.variable == var
                    assert entry.rule_lhs == var
                    assert entry.start == start
                    assert entry.length == length
                    if entry.source == "terminal":
                        assert length == 1
                        assert entry.token == table.tokens[start]
                        assert entry.rule_rhs == (entry.token,)
                        assert entry.split is None
                        assert entry.left_variable is None
                        assert entry.right_variable is None
                        assert (entry.token,) in grammar.get_productions(var)
                    else:
                        assert entry.source == "binary"
                        assert length >= 2
                        assert entry.split is not None
                        assert 1 <= entry.split < length
                        assert entry.left_variable is not None
                        assert entry.right_variable is not None
                        assert entry.rule_rhs == (
                            entry.left_variable,
                            entry.right_variable,
                        )
                        assert entry.rule_rhs in grammar.get_productions(var)
                        assert entry.left_variable in table.cell(start, entry.split)
                        assert entry.right_variable in table.cell(
                            start + entry.split,
                            length - entry.split,
                        )

    # Không có khóa trace mồ côi nằm ngoài bảng DP.
    for (start, length, var), entries in result.trace.items():
        assert var in table.cell(start, length)
        assert len(entries) >= 1


def _reconstruct_yield(
    result: CYKResult,
    start: int = 0,
    length: int | None = None,
    variable: str | None = None,
) -> tuple[str, ...]:
    """Lần theo backpointer đầu tiên từ đỉnh về lá để xác nhận đúng dãy token."""
    span_len = result.table.size if length is None else length
    var = result.start_symbol if variable is None else variable
    entries = result.traces_for(start, span_len, var)
    assert len(entries) >= 1
    entry = entries[0]

    if entry.source == "terminal":
        assert entry.token is not None
        return (entry.token,)

    assert entry.split is not None
    assert entry.left_variable is not None
    assert entry.right_variable is not None
    left_yield = _reconstruct_yield(result, start, entry.split, entry.left_variable)
    right_yield = _reconstruct_yield(
        result,
        start + entry.split,
        span_len - entry.split,
        entry.right_variable,
    )
    return left_yield + right_yield


def _count_parse_trees(result: CYKResult) -> int:
    """Đếm tổng số cây dẫn xuất khác nhau lưu trong cấu trúc trace CYK."""
    if not result.accepted or result.table.size == 0:
        return 0

    memo: dict[tuple[int, int, str], int] = {}

    def _dfs(start: int, length: int, var: str) -> int:
        key = (start, length, var)
        if key in memo:
            return memo[key]
        total = 0
        for entry in result.traces_for(start, length, var):
            if entry.source == "terminal":
                total += 1
            else:
                assert entry.split is not None
                assert entry.left_variable is not None
                assert entry.right_variable is not None
                total += _dfs(start, entry.split, entry.left_variable) * _dfs(
                    start + entry.split,
                    length - entry.split,
                    entry.right_variable,
                )
        memo[key] = total
        return total

    return _dfs(0, result.table.size, result.start_symbol)


# Nhóm 1: Accepted, Rejected, chuỗi rỗng, độ dài 1 và terminal lạ
class TestCYKBasicMembership:
    """Kiểm thử kết luận Accepted/Rejected cơ bản và các trường hợp biên thường gặp."""

    @pytest.mark.parametrize(
        "word,expected",
        [
            ("baaba", True),
            ("bab", True),
            ("ab", True),
            ("ba", True),
            ("", False),
            ("a", False),
            ("b", False),
            ("aba", False),
            ("aab", False),
            ("baabb", False),
            ("bbbbb", False),
        ],
    )
    def test_classic_cnf_accepted_and_rejected_matrix(
        self, word: str, expected: bool
    ) -> None:
        grammar = _classic_cnf()
        result = run_cyk(grammar, list(word))

        assert result.accepted is expected
        _assert_cyk_invariants(grammar, result)
        if expected:
            assert _reconstruct_yield(result) == tuple(word)

    def test_single_token_word_accepted_and_rejected(self) -> None:
        # Độ dài 1 được chấp nhận (single-char & multi-char terminal)
        g_single = Grammar(
            variables={"S", "A", "B"},
            terminals={"a", "b"},
            productions={"S": {("a",), ("A", "B")}, "A": {("a",)}, "B": {("b",)}},
            start_symbol="S",
        )
        res_acc = run_cyk(g_single, ["a"])
        assert res_acc.accepted is True
        assert res_acc.table.cell(0, 1) == {"S", "A"}
        _assert_cyk_invariants(g_single, res_acc)
        assert _reconstruct_yield(res_acc) == ("a",)

        res_rej = run_cyk(g_single, ["b"])
        assert res_rej.accepted is False
        assert res_rej.table.cell(0, 1) == {"B"}
        _assert_cyk_invariants(g_single, res_rej)

        # Terminal nhiều ký tự độ dài 1 được chấp nhận
        g_id = Grammar(
            variables={"S"},
            terminals={"id"},
            productions={"S": {("id",)}},
            start_symbol="S",
        )
        res_id = run_cyk_word(g_id, "id")
        assert res_id.accepted is True
        assert res_id.table.tokens == ("id",)
        _assert_cyk_invariants(g_id, res_id)

    @pytest.mark.parametrize("empty_input", ["", "   ", "ε", "  ε  "])
    def test_empty_word_and_epsilon_symbol_handling(self, empty_input: str) -> None:
        g_with_eps = Grammar(
            variables={"S0", "S", "T_A", "T_B"},
            terminals={"a", "b"},
            productions={
                "S0": {EPSILON, ("T_A", "T_B")},
                "S": {("T_A", "T_B")},
                "T_A": {("a",)},
                "T_B": {("b",)},
            },
            start_symbol="S0",
        )
        res_acc = run_cyk_word(g_with_eps, empty_input)
        assert res_acc.accepted is True
        assert res_acc.table.size == 0
        _assert_cyk_invariants(g_with_eps, res_acc)

        g_no_eps = _classic_cnf()
        res_rej = run_cyk_word(g_no_eps, empty_input)
        assert res_rej.accepted is False
        assert res_rej.table.size == 0
        _assert_cyk_invariants(g_no_eps, res_rej)

    def test_unknown_terminals_mixed_outside_alphabet_and_without_producer(
        self,
    ) -> None:
        grammar = Grammar(
            variables={"S", "A"},
            terminals={"a", "z"},
            productions={"S": {("A", "A"), ("a",)}, "A": {("a",)}},
            start_symbol="S",
        )

        # 'z' thuộc Σ nhưng không có luật sinh; 'x' nằm ngoài Σ
        result = run_cyk(grammar, ["a", "z", "x", "z"])

        assert result.accepted is False
        assert result.unknown_tokens == ("z", "x", "z")
        assert result.tokens_not_in_grammar == ("x",)
        assert result.tokens_without_producer == ("z", "z")
        assert result.table.cell(0, 1) == {"S", "A"}
        assert result.table.cell(1, 1) == set()
        assert result.table.cell(2, 1) == set()
        assert result.table.cell(3, 1) == set()
        _assert_cyk_invariants(grammar, result)


# Nhóm 2: Kiểm tra toàn bộ bảng DP và cấu trúc trace/backpointer
class TestCYKDPTableAndTrace:
    """Kiểm chứng từng ô trong bảng tam giác DP và chuỗi backpointer tái dựng."""

    def test_classic_baaba_matches_all_15_dp_cells(self) -> None:
        grammar = _classic_cnf()
        result = run_cyk(grammar, list("baaba"))

        expected_rows = [
            [{"B"}, {"A", "C"}, {"A", "C"}, {"B"}, {"A", "C"}],
            [{"A", "S"}, {"B"}, {"C", "S"}, {"A", "S"}],
            [set(), {"B"}, {"B"}],
            [set(), {"A", "C", "S"}],
            [{"A", "C", "S"}],
        ]

        assert result.accepted is True
        assert result.table.rows == expected_rows
        _assert_cyk_invariants(grammar, result)
        assert _reconstruct_yield(result) == ("b", "a", "a", "b", "a")

    def test_trace_entries_for_baaba_top_cell_and_nonzero_start(self) -> None:
        grammar = _classic_cnf()
        result = run_cyk(grammar, list("baaba"))

        # Ô đỉnh (0, 5) cho biến S có 2 cách chia hợp lệ:
        # split = 1 ((0,1)={B}, (1,4)={A,C,S}) qua S -> B C
        # split = 2 ((0,2)={A,S}, (2,3)={B}) qua S -> A B
        top_s = result.traces_for(0, 5, "S")
        assert len(top_s) == 2
        assert set(top_s) == {
            CYKTraceEntry(
                variable="S",
                rule_rhs=("B", "C"),
                start=0,
                length=5,
                source="binary",
                split=1,
                left_variable="B",
                right_variable="C",
            ),
            CYKTraceEntry(
                variable="S",
                rule_rhs=("A", "B"),
                start=0,
                length=5,
                source="binary",
                split=2,
                left_variable="A",
                right_variable="B",
            ),
        }

        # Ô nội bộ có start > 0: (1, 4) cho đoạn "aaba"
        # S -> AB (split=1) và S -> BC (split=3); A -> BA (split=2, 3); C -> AB (split=1)
        sub_s = result.traces_for(1, 4, "S")
        sub_a = result.traces_for(1, 4, "A")
        sub_c = result.traces_for(1, 4, "C")
        assert {e.split for e in sub_s} == {1, 3}
        assert {e.split for e in sub_a} == {2, 3}
        assert {e.split for e in sub_c} == {1}
        for e in (*sub_s, *sub_a, *sub_c):
            assert e.start == 1
            assert e.length == 4
            assert e.left_variable in result.table.cell(1, e.split)
            assert e.right_variable in result.table.cell(1 + e.split, 4 - e.split)

    def test_rejected_word_still_fills_valid_subspans_and_traces(self) -> None:
        grammar = _classic_cnf()
        result = run_cyk(grammar, list("aab"))

        assert result.accepted is False
        # Đoạn con "ab" tại (1, 2) vẫn sinh được S và C dù toàn chuỗi "aab" bị từ chối.
        assert result.table.cell(1, 2) == {"C", "S"}
        assert result.table.cell(0, 3) == {"B"}
        assert "S" not in result.table.cell(0, 3)
        _assert_cyk_invariants(grammar, result)


# Nhóm 3: Văn phạm mơ hồ và nhiều cách sinh
class TestCYKAmbiguityAndMultipleDerivations:
    """Kiểm chứng bảo toàn mọi split và nhiều luật cùng sinh trên văn phạm mơ hồ."""

    @pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6])
    def test_ambiguous_ss_grammar_matches_catalan_tree_count(self, n: int) -> None:
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("S", "S"), ("a",)}},
            start_symbol="S",
        )
        result = run_cyk(grammar, ["a"] * n)

        assert result.accepted is True
        _assert_cyk_invariants(grammar, result)
        assert _reconstruct_yield(result) == ("a",) * n

        if n >= 2:
            top_splits = [e.split for e in result.traces_for(0, n, "S")]
            assert top_splits == list(range(1, n))

        # Số cây dẫn xuất của S -> SS | a trên chuỗi độ dài n là số Catalan C_{n-1}.
        catalan = math.comb(2 * (n - 1), n - 1) // n
        assert _count_parse_trees(result) == catalan

    def test_multiple_distinct_rules_at_same_split_preserved(self) -> None:
        grammar = Grammar(
            variables={"S", "A", "B", "C", "D"},
            terminals={"a", "b"},
            productions={
                "S": {("A", "B"), ("C", "D")},
                "A": {("a",)},
                "C": {("a",)},
                "B": {("b",)},
                "D": {("b",)},
            },
            start_symbol="S",
        )
        result = run_cyk(grammar, ["a", "b"])

        assert result.accepted is True
        top_traces = result.traces_for(0, 2, "S")
        assert len(top_traces) == 2
        assert {e.rule_rhs for e in top_traces} == {("A", "B"), ("C", "D")}
        assert all(e.split == 1 for e in top_traces)
        assert _count_parse_trees(result) == 2
        _assert_cyk_invariants(grammar, result)

    def test_ambiguous_arithmetic_grammar_after_cnf_has_multiple_derivations(
        self,
    ) -> None:
        _, cnf = _to_cnf("E -> E + E | E * E | id", start_symbol="E")
        result = run_cyk_word(cnf, "id + id * id")

        assert result.accepted is True
        assert _count_parse_trees(result) == 2
        _assert_cyk_invariants(cnf, result)
        assert _reconstruct_yield(result) == ("id", "+", "id", "*", "id")


# Nhóm 4: Chuỗi dài và văn phạm không sinh chuỗi
class TestCYKLongStringsAndEmptyLanguages:
    """Kiểm thử chuỗi dài (n >= 20) và các dạng văn phạm ngôn ngữ rỗng / chỉ có ε."""

    def test_long_anbn_string_length_24(self) -> None:
        _, cnf = _to_cnf("S -> a S b | a b")

        res_acc = run_cyk_word(cnf, "a" * 12 + "b" * 12)
        res_rej_left = run_cyk_word(cnf, "a" * 12 + "b" * 11)
        res_rej_right = run_cyk_word(cnf, "a" * 11 + "b" * 12)

        assert res_acc.accepted is True
        assert res_acc.table.size == 24
        assert _reconstruct_yield(res_acc) == ("a",) * 12 + ("b",) * 12
        _assert_cyk_invariants(cnf, res_acc)

        assert res_rej_left.accepted is False
        assert res_rej_right.accepted is False

    def test_long_balanced_parentheses_length_20(self) -> None:
        _, cnf = _to_cnf("S -> ( S ) | S S | ε")
        valid_word = "((()())(()))(()(()))"
        invalid_word = "((()())(()))(()(())))"

        res_acc = run_cyk_word(cnf, valid_word)
        res_rej = run_cyk_word(cnf, invalid_word)

        assert len(valid_word) == 20
        assert res_acc.accepted is True
        assert _reconstruct_yield(res_acc) == tuple(valid_word)
        _assert_cyk_invariants(cnf, res_acc)
        assert res_rej.accepted is False

    def test_long_arithmetic_expression_21_tokens(self) -> None:
        _, cnf = _to_cnf(
            "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num",
            start_symbol="E",
        )
        valid_expr = "id + num * id + ( id + num ) * id + num * id + id + num"
        invalid_expr = "id + * id + num * id + id * num + id + num"

        res_acc = run_cyk_word(cnf, valid_expr)
        res_rej = run_cyk_word(cnf, invalid_expr)

        assert res_acc.table.size == 21
        assert res_acc.accepted is True
        _assert_cyk_invariants(cnf, res_acc)
        assert _reconstruct_yield(res_acc) == res_acc.table.tokens
        assert res_rej.accepted is False

    def test_long_ambiguous_word_length_25(self) -> None:
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("S", "S"), ("a",)}},
            start_symbol="S",
        )
        result = run_cyk(grammar, ["a"] * 25)

        assert result.accepted is True
        assert result.table.size == 25
        assert len(result.traces_for(0, 25, "S")) == 24
        _assert_cyk_invariants(grammar, result)

    def test_empty_language_grammars_reject_all_words(self) -> None:
        # 1. Grammar rỗng mặc định
        empty_default = Grammar()
        for tokens in ([], ["a"], ["a", "b"]):
            res = run_cyk(empty_default, tokens)
            assert res.accepted is False
            _assert_cyk_invariants(empty_default, res)

        # 2. Đầu ra pipeline của văn phạm chu trình vô ích L(G) = ∅
        _, empty_cnf = _to_cnf("S -> A\nA -> B\nB -> A")
        assert empty_cnf.productions == {}
        for word in ("", "a", "aa"):
            res = run_cyk_word(empty_cnf, word)
            assert res.accepted is False
            _assert_cyk_invariants(empty_cnf, res)

        # 3. Văn phạm CNF chỉ có luật nhị phân S -> S S (không có terminal rule)
        binary_only = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("S", "S")}},
            start_symbol="S",
        )
        assert validateCNF(binary_only).is_cnf is True
        for tokens in ([], ["a"], ["a", "a"]):
            res = run_cyk(binary_only, tokens)
            assert res.accepted is False
            _assert_cyk_invariants(binary_only, res)

    def test_epsilon_only_language_accepts_only_empty_word(self) -> None:
        _, eps_cnf = _to_cnf("S -> ε")

        assert run_cyk_word(eps_cnf, "").accepted is True
        assert run_cyk_word(eps_cnf, "ε").accepted is True
        assert run_cyk_word(eps_cnf, "a").accepted is False
        assert run_cyk_word(eps_cnf, "aa").accepted is False


# Nhóm 5: So sánh tự động membership giữa CFG trước chuyển đổi và CNF sau chuyển đổi
CFG_VS_CNF_CASES: list[tuple[str, str, str | None, list[str]]] = [
    (
        "G1_anbn_nonempty",
        "S -> a S b | a b",
        "S",
        ["", "a", "b", "ab", "ba", "aabb", "aaabbb", "aab", "abb", "abab", "aaaabbbb"],
    ),
    (
        "G2_anbn_with_epsilon",
        "S -> a S b | ε",
        "S",
        ["", "a", "b", "ab", "ba", "aabb", "aaabbb", "aab", "abb", "abab"],
    ),
    (
        "G3_general_eps_unit_useless",
        "S -> a A b | B | ε\nA -> a A | a\nB -> C\nC -> c\nU -> z",
        "S",
        ["", "c", "aab", "aaab", "aaaab", "ab", "a", "b", "cc", "z", "azb"],
    ),
    (
        "G4_left_recursive_arithmetic",
        "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id | num",
        "E",
        [
            "",
            "id",
            "num",
            "id + num",
            "id + id * num",
            "( id + num ) * id",
            "( ( id ) )",
            "id +",
            "* id",
            "( id + num",
            "id num",
            "+ id",
        ],
    ),
    (
        "G5_balanced_parens_dyck",
        "S -> ( S ) | S S | ε",
        "S",
        ["", "()", "(())", "()()", "(()())", "((()))()", "(", ")", ")(", "(()", "())"],
    ),
    (
        "G6_palindrome_ab",
        "S -> a S a | b S b | a | b | ε",
        "S",
        ["", "a", "b", "aa", "bb", "aba", "bab", "abba", "aabaa", "ab", "aabb", "abab"],
    ),
    (
        "G7_unit_and_nullable_cycle",
        "S -> A\nA -> B | a\nB -> A | ε",
        "S",
        ["", "a", "aa", "b"],
    ),
    (
        "G8_empty_language_cycle",
        "S -> A\nA -> B\nB -> A",
        "S",
        ["", "a", "b", "ab"],
    ),
]


class TestCFGvsCNFMembershipEquivalence:
    """Đối chiếu tự động Accepted/Rejected giữa CFG gốc (Earley) và CNF sau chuyển đổi (CYK)."""

    def test_earley_oracle_sanity_on_raw_cfg(self) -> None:
        g_arith = _parse_valid(
            "E -> E + T | T\nT -> T * F | F\nF -> ( E ) | id",
            start_symbol="E",
        )
        assert earley_accepts(g_arith, ["id", "+", "id", "*", "id"]) is True
        assert earley_accepts(g_arith, ["(", "id", "+", "id", ")"]) is True
        assert earley_accepts(g_arith, ["id", "+", "*"]) is False
        assert earley_accepts(g_arith, []) is False

        g_cycle = _parse_valid("S -> A\nA -> B | a\nB -> A | ε")
        assert earley_accepts(g_cycle, []) is True
        assert earley_accepts(g_cycle, ["a"]) is True
        assert earley_accepts(g_cycle, ["a", "a"]) is False

    @pytest.mark.parametrize(
        "name,cfg_text,start_symbol,words",
        CFG_VS_CNF_CASES,
        ids=[case[0] for case in CFG_VS_CNF_CASES],
    )
    def test_cfg_and_cnf_membership_match_for_all_words(
        self,
        name: str,
        cfg_text: str,
        start_symbol: str | None,
        words: list[str],
    ) -> None:
        raw_cfg, cnf = _to_cnf(cfg_text, start_symbol=start_symbol)
        # Dùng chung tập terminal hợp nhất để cùng 1 danh sách token chạy cả hai phía.
        shared_terminals = raw_cfg.terminals | cnf.terminals

        for word in words:
            tokens = tokenize_word(word, terminals=shared_terminals)
            cfg_accepted = earley_accepts(raw_cfg, tokens)
            cyk_result = run_cyk(cnf, tokens)

            assert cyk_result.accepted is cfg_accepted, (
                f"[{name}] Lệch membership với chuỗi {word!r} (tokens={tokens}): "
                f"CFG={cfg_accepted}, CNF/CYK={cyk_result.accepted}"
            )
            _assert_cyk_invariants(cnf, cyk_result)
            if cyk_result.accepted and cyk_result.table.size > 0:
                assert _reconstruct_yield(cyk_result) == tuple(tokens)

    @pytest.mark.parametrize(
        "cfg_text,predicate",
        [
            (
                "S -> a S b | a b",
                lambda w: len(w) >= 2
                and len(w) % 2 == 0
                and w == "a" * (len(w) // 2) + "b" * (len(w) // 2),
            ),
            (
                "S -> a S b | ε",
                lambda w: len(w) % 2 == 0
                and w == "a" * (len(w) // 2) + "b" * (len(w) // 2),
            ),
            (
                "S -> a S a | b S b | a | b | ε",
                lambda w: w == w[::-1],
            ),
        ],
        ids=["anbn_nonempty", "anbn_with_epsilon", "palindrome_ab"],
    )
    def test_exhaustive_binary_strings_length_0_to_6_match_cfg_cnf_and_math(
        self, cfg_text: str, predicate
    ) -> None:
        raw_cfg, cnf = _to_cnf(cfg_text)

        for length in range(7):
            for chars in itertools.product("ab", repeat=length):
                word = "".join(chars)
                tokens = list(chars)
                expected_math = predicate(word)
                cfg_acc = earley_accepts(raw_cfg, tokens)
                cnf_acc = run_cyk(cnf, tokens).accepted

                assert cfg_acc is expected_math
                assert cnf_acc is cfg_acc


# Nhóm 6: Hợp đồng đầu vào, bất biến, determinism và JSON
class TestCYKContractsAndDeterminism:
    """Kiểm tra chặt hợp đồng kiểu dữ liệu, lỗi CNF, bất biến và tính xác định."""

    def test_accepts_tuple_tokens_and_alias_runCYK(self) -> None:
        grammar = _classic_cnf()
        res_list = run_cyk(grammar, ["b", "a", "a", "b", "a"])
        res_tuple = runCYK(grammar, ("b", "a", "a", "b", "a"))

        assert res_list.accepted is True
        assert res_tuple.to_dict() == res_list.to_dict()

    @pytest.mark.parametrize(
        "bad_tokens,exc_type",
        [
            ("baaba", TypeError),
            (b"baaba", TypeError),
            (None, TypeError),
            (123, TypeError),
            (["a", None], TypeError),
            (["a", 1], TypeError),
            (["a", ""], ValueError),
            ([""], ValueError),
        ],
    )
    def test_rejects_invalid_token_sequences(
        self, bad_tokens: object, exc_type: type[Exception]
    ) -> None:
        with pytest.raises(exc_type):
            run_cyk(_classic_cnf(), bad_tokens)  # type: ignore[arg-type]

    @pytest.mark.parametrize("bad_word", [None, 123, ["a"], {"w": "a"}])
    def test_run_cyk_word_rejects_non_string_word(self, bad_word: object) -> None:
        with pytest.raises(TypeError):
            run_cyk_word(_classic_cnf(), bad_word)  # type: ignore[arg-type]

    @pytest.mark.parametrize(
        "bad_grammar,expected_code",
        [
            (
                Grammar(
                    variables={"S", "A"},
                    terminals={"a"},
                    productions={"S": {("A",)}, "A": {("a",)}},
                    start_symbol="S",
                ),
                "UNIT_PRODUCTION",
            ),
            (
                Grammar(
                    variables={"S", "A"},
                    terminals={"a"},
                    productions={"S": {("A", "A")}, "A": {EPSILON, ("a",)}},
                    start_symbol="S",
                ),
                "EPSILON_NOT_START",
            ),
            (
                Grammar(
                    variables={"S", "A"},
                    terminals={"a"},
                    productions={"S": {("a", "A")}, "A": {("a",)}},
                    start_symbol="S",
                ),
                "TERMINAL_IN_BINARY",
            ),
            (
                Grammar(
                    variables={"S", "A"},
                    terminals={"a"},
                    productions={"S": {("A", "A", "A")}, "A": {("a",)}},
                    start_symbol="S",
                ),
                "LONG_RHS",
            ),
            (
                Grammar(
                    variables={"S", "a"},
                    terminals={"a"},
                    productions={"S": {("a",)}},
                    start_symbol="S",
                ),
                "OVERLAPPING_SYMBOL_SETS",
            ),
            (
                Grammar(
                    variables={"S", "A"},
                    terminals={"a"},
                    productions={"S": {EPSILON, ("S", "A")}, "A": {("a",)}},
                    start_symbol="S",
                ),
                "START_ON_RHS_WITH_EPSILON",
            ),
        ],
    )
    def test_rejects_all_major_non_cnf_violations(
        self, bad_grammar: Grammar, expected_code: str
    ) -> None:
        with pytest.raises(ValueError, match=expected_code):
            run_cyk(bad_grammar, ["a"])

    def test_immutability_and_determinism_three_runs(self) -> None:
        _, cnf = _to_cnf("S -> ( S ) | S S | ε")
        tokens = list("(()())")
        grammar_snap = copy.deepcopy(cnf)
        tokens_snap = list(tokens)

        runs = [run_cyk(cnf, tokens) for _ in range(3)]
        payloads = [json.dumps(r.to_dict(), sort_keys=True) for r in runs]

        assert cnf.to_dict() == grammar_snap.to_dict()
        assert tokens == tokens_snap
        assert payloads[0] == payloads[1] == payloads[2]

        # traces_for trả về tuple bất biến; sửa bảng kết quả lần 1 không ảnh hưởng lần 2.
        assert isinstance(runs[0].traces_for(0, 6, cnf.start_symbol), tuple)
        runs[0].table.cell(0, 6).add("MUTATED")
        assert "MUTATED" not in runs[1].table.cell(0, 6)

    def test_initialize_cyk_and_run_cyk_consistent_base_row(self) -> None:
        grammar = _classic_cnf()
        tokens = list("baaba")
        init_res = initialize_cyk(grammar, tokens)
        full_res = run_cyk(grammar, tokens)

        assert init_res.table.cells == init_res.table.rows
        assert init_res.table.rows[0] == full_res.table.rows[0]
        assert init_res.unknown_tokens == full_res.unknown_tokens
        assert init_res.traces_for(0, 1, "B") == full_res.traces_for(0, 1, "B")
        assert init_res.to_dict()["table"]["size"] == 5


# Nhóm 7: Kiểm chứng cấu trúc kích thước cho phân tích độ phức tạp R13
class TestCYKComplexitySanity:
    """Xác minh số ô DP và số phép chia khớp công thức lý thuyết O(n²) / O(n³)."""

    @pytest.mark.parametrize("n", [0, 1, 5, 10, 20])
    def test_triangular_table_cell_count_equals_n_n_plus_1_over_2(
        self, n: int
    ) -> None:
        grammar = Grammar(
            variables={"S"},
            terminals={"a"},
            productions={"S": {("S", "S"), ("a",)}},
            start_symbol="S",
        )
        result = run_cyk(grammar, ["a"] * n)

        total_cells = sum(len(row) for row in result.table.rows)
        assert total_cells == n * (n + 1) // 2

        # Với S -> SS | a, mọi ô độ dài L >= 2 có đúng L - 1 split -> tổng split = C(n+1, 3).
        total_binary_entries = sum(
            len(entries)
            for (start, length, _), entries in result.trace.items()
            if length >= 2
        )
        expected_splits = n * (n - 1) * (n + 1) // 6 if n >= 2 else 0
        assert total_binary_entries == expected_splits

    def test_convert_cfg_text_pipeline_to_cyk_roundtrip(self) -> None:
        pipeline = convert_cfg_text_to_cnf_with_trace("S -> a S b | a b")
        assert pipeline.success and pipeline.output_grammar is not None
        assert pipeline.output_grammar.start_symbol == "S"
        assert pipeline.output_grammar.production_count() == 5

        res = run_cyk_word(pipeline.output_grammar, "aaabbb")
        assert res.accepted is True
        _assert_cyk_invariants(pipeline.output_grammar, res)
