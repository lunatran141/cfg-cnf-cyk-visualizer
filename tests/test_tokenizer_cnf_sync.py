"""Kiểm thử đồng bộ tokenizer (toán tử, biến có '_', tokenize_word) và Grammar.productions."""

import pytest

from app.algorithms.cnf import (
    binarize,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    validateCNF,
)
from app.models.grammar import EPSILON, Grammar
from app.services.diagnostics import ErrorCode
from app.services.parser import parseGrammar
from app.services.tokenizer import tokenize_line, tokenize_word


def _serialize_grammar(grammar: Grammar) -> str:
    lines = []
    ordered_lhs = sorted(
        grammar.productions.keys(),
        key=lambda var: (0 if var == grammar.start_symbol else 1, var),
    )
    for lhs in ordered_lhs:
        rules = sorted(grammar.productions[lhs])
        alts = ["ε" if rhs == EPSILON else " ".join(rhs) for rhs in rules]
        lines.append(f"{lhs} -> {' | '.join(alts)}")
    return "\n".join(lines)


def _run_pipeline(text: str) -> Grammar:
    parsed = parseGrammar(text)
    assert parsed.success and parsed.grammar is not None, parsed.errors
    g1 = removeEpsilon(parsed.grammar).grammar
    g2 = removeUnit(g1).grammar
    g3 = removeUseless(g2).grammar
    g4 = replaceTerminals(g3).grammar
    return binarize(g4).grammar


class TestOperatorTerminals:
    """Kiểm thử toán tử +, -, *, /, (, ) trong tokenizer và parser."""

    def test_arithmetic_expression_grammar(self):
        text = (
            "E -> E + T | E - T | T\n"
            "T -> T * F | T / F | F\n"
            "F -> ( E ) | id | num"
        )
        res = parseGrammar(text)

        assert res.success and res.grammar is not None
        assert res.grammar.terminals == {"+", "-", "*", "/", "(", ")", "id", "num"}
        assert ("E", "-", "T") in res.grammar.get_productions("E")
        assert ("(", "E", ")") in res.grammar.get_productions("F")

        # Hỗ trợ dấu trừ toán học Unicode '−' (U+2212) tương đương '-' ASCII
        unicode_minus_res = parseGrammar("E → E − T | T\nT → id")
        assert unicode_minus_res.success and unicode_minus_res.grammar is not None
        assert unicode_minus_res.grammar.terminals == {"-", "id"}
        assert ("E", "-", "T") in unicode_minus_res.grammar.get_productions("E")

    def test_balanced_parentheses_grammar(self):
        res = parseGrammar("S -> ( S ) | S S | ε")

        assert res.success and res.grammar is not None
        assert res.grammar.terminals == {"(", ")"}
        assert res.grammar.productions["S"] == {("(", "S", ")"), ("S", "S"), EPSILON}

    def test_arrow_priority_over_minus(self):
        tokens = tokenize_line("E -> -T | E-T")
        assert [(t.type, t.value) for t in tokens] == [
            ("VARIABLE", "E"),
            ("ARROW", "->"),
            ("TERMINAL", "-"),
            ("VARIABLE", "T"),
            ("PIPE", "|"),
            ("VARIABLE", "E"),
            ("TERMINAL", "-"),
            ("VARIABLE", "T"),
        ]

    def test_broken_arrow_minus_only_reports_missing_arrow(self):
        res = parseGrammar("S - a")
        assert not res.success
        assert res.errors[0].code == ErrorCode.MISSING_ARROW


class TestUnderscoreVariablesAndRoundTrip:
    """Kiểm thử tên biến chứa dấu '_' và round-trip CNF qua parseGrammar."""

    @pytest.mark.parametrize("var", ["T_A", "T_ID", "T_NUM", "T_SYM", "T_SYM_1", "T_A_1", "S0_1'"])
    def test_valid_underscore_variable_tokens(self, var):
        tokens = tokenize_line(f"{var} -> a")
        assert tokens[0].type == "VARIABLE"
        assert tokens[0].value == var

    def test_adjacent_variables_still_split(self):
        tokens = tokenize_line("S0 -> AB | A1B'")
        vars_only = [t.value for t in tokens if t.type == "VARIABLE"]
        assert vars_only == ["S0", "A", "B", "A1", "B'"]

    @pytest.mark.parametrize("bad_line", ["_A -> a", "A_ -> a", "T__A -> a", "S -> a_b"])
    def test_malformed_underscores_rejected(self, bad_line):
        res = parseGrammar(bad_line)
        assert not res.success
        assert any(err.code == ErrorCode.INVALID_SYMBOL for err in res.errors)

    @pytest.mark.parametrize(
        "text",
        [
            "E -> E + T | E - T | T\nT -> T * F | T / F | F\nF -> ( E ) | id | num",
            "S -> ( S ) | S S | ε",
            "S -> a S b | ε",
            "S -> A B | id\nA -> a A | ε\nB -> num | ε",
            "S -> ε",
        ],
    )
    def test_cnf_output_roundtrips_through_parser(self, text):
        cnf = _run_pipeline(text)
        assert validateCNF(cnf).is_cnf

        serialized = _serialize_grammar(cnf)
        reparsed = parseGrammar(serialized, start_symbol=cnf.start_symbol)

        assert reparsed.success and reparsed.grammar is not None, (serialized, reparsed.errors)
        assert reparsed.grammar.to_dict() == cnf.to_dict()


class TestTokenizeWordForCYK:
    """Kiểm thử quy ước tách token chuỗi kiểm tra w cho CYK (T13/T14)."""

    @pytest.mark.parametrize("raw", ["", "   ", "\t\n", "ε", "  ε  "])
    def test_empty_and_epsilon_words(self, raw):
        assert tokenize_word(raw) == []

    def test_whitespace_separated_tokens(self):
        assert tokenize_word("id + num * id") == ["id", "+", "num", "*", "id"]
        assert tokenize_word("  i   d  ") == ["i", "d"]
        assert tokenize_word("  i   d  ", terminals={"id", "i", "d"}) == ["i", "d"]
        assert tokenize_word("( id + num )") == ["(", "id", "+", "num", ")"]
        assert tokenize_word("(id + num) * id") == ["(", "id", "+", "num", ")", "*", "id"]
        assert tokenize_word(
            "(id + num) * (id − num)",
            terminals={"id", "num", "+", "-", "*", "(", ")"},
        ) == ["(", "id", "+", "num", ")", "*", "(", "id", "-", "num", ")"]

    def test_compact_word_default_pattern(self):
        assert tokenize_word("baaba") == ["b", "a", "a", "b", "a"]
        assert tokenize_word("id+num") == ["id", "+", "num"]
        assert tokenize_word("((id))") == ["(", "(", "id", ")", ")"]

    def test_compact_word_respects_grammar_terminals(self):
        # Grammar chỉ có terminal đơn 'i', 'd' nên không gộp thành 'id'.
        assert tokenize_word("id", terminals={"i", "d"}) == ["i", "d"]
        # Grammar có 'id' và 'num' thì ưu tiên khớp dài nhất.
        assert tokenize_word("(id+num)", terminals={"id", "num", "+", "(", ")"}) == [
            "(", "id", "+", "num", ")"
        ]
        # Ký hiệu lạ vẫn giữ lại để CYK trả Rejected rõ ràng.
        assert tokenize_word("id@x", terminals={"id"}) == ["id", "@", "x"]

    def test_empty_terminals_set_splits_chars(self):
        assert tokenize_word("ab", terminals=set()) == ["a", "b"]

    @pytest.mark.parametrize("bad", [None, 123, ["a"]])
    def test_invalid_word_type_raises_type_error(self, bad):
        with pytest.raises(TypeError):
            tokenize_word(bad)


class TestProductionsConsistency:
    """Kiểm thử không còn key set() rỗng trong Grammar.productions."""

    def test_remove_unit_omits_empty_production_keys(self):
        g = Grammar(variables={"S", "A"}, terminals={"a"}, start_symbol="S")
        g.add_production("S", ("A",))
        g.add_production("S", ("a",))

        res = removeUnit(g)
        assert "A" in res.grammar.variables
        assert "A" not in res.grammar.productions
        assert all(rules for rules in res.grammar.productions.values())

    def test_replace_terminals_and_binarize_omit_empty_keys(self):
        g = Grammar(variables={"S", "A"}, terminals=set(), start_symbol="S")

        t_res = replaceTerminals(g)
        assert t_res.grammar.productions == {}
        assert t_res.grammar.to_dict() == g.to_dict()

        b_res = binarize(t_res.grammar)
        assert b_res.grammar.productions == {}
        assert b_res.grammar.to_dict() == g.to_dict()

    def test_pipeline_empty_language_and_start_epsilon_consistency(self):
        empty_cnf = _run_pipeline("S -> A\nA -> B\nB -> A")
        assert empty_cnf.productions == {}
        assert empty_cnf.variables == {"S"}
        assert validateCNF(empty_cnf).is_cnf

        eps_cnf = _run_pipeline("S -> ε")
        assert eps_cnf.productions == {eps_cnf.start_symbol: {EPSILON}}
        assert all(rules for rules in eps_cnf.productions.values())
        assert validateCNF(eps_cnf).is_cnf
