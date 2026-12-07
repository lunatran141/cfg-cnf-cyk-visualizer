"""Bộ kiểm thử đơn vị và tích hợp cho T08 (replaceTerminals & binarize)."""

from collections import deque
import json

import pytest

from app.algorithms.cnf import (
    BinarizeResult,
    BinarizeStepLog,
    ReplaceTerminalsResult,
    TerminalStepLog,
    binarize,
    binarize_productions,
    removeEpsilon,
    removeUnit,
    removeUseless,
    replaceTerminals,
    replace_terminals,
)
from app.models.grammar import EPSILON, Grammar
from app.services.parser import parseGrammar


def _derive_bounded_language(
    grammar: Grammar,
    max_len: int = 5,
    max_steps: int = 12,
    max_states: int = 5000,
) -> set[tuple[str, ...]]:
    """Sinh các chuỗi terminal độ dài <= max_len bằng BFS dẫn xuất trái nhất."""
    start = (grammar.start_symbol,)
    queue = deque([(start, 0)])
    visited = {start}
    language: set[tuple[str, ...]] = set()

    while queue and len(visited) < max_states:
        sentential, steps = queue.popleft()
        var_idx = None
        for idx, sym in enumerate(sentential):
            if sym in grammar.variables:
                var_idx = idx
                break

        if var_idx is None:
            if len(sentential) <= max_len:
                language.add(sentential)
            continue

        if steps >= max_steps:
            continue

        lhs = sentential[var_idx]
        for rhs in grammar.get_productions(lhs):
            next_sentential = sentential[:var_idx] + rhs + sentential[var_idx + 1 :]
            if len(next_sentential) <= max_len + 4 and next_sentential not in visited:
                visited.add(next_sentential)
                queue.append((next_sentential, steps + 1))

    return language


def _assert_valid_cnf(grammar: Grammar) -> None:
    """Kiểm tra mọi luật sinh trong grammar đều đúng dạng chuẩn Chomsky (CNF)."""
    for lhs, prods in grammar.productions.items():
        assert lhs in grammar.variables
        for rhs in prods:
            if rhs == EPSILON:
                assert lhs == grammar.start_symbol
            elif len(rhs) == 1:
                assert rhs[0] in grammar.terminals
            elif len(rhs) == 2:
                assert rhs[0] in grammar.variables
                assert rhs[1] in grammar.variables
            else:
                pytest.fail(f"Luật không hợp lệ trong CNF: {lhs} -> {rhs}")


def test_replace_terminals_mixed_and_reuse():
    """Thay terminal trong vế phải dài và tái sử dụng biến trung gian đã tạo."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("a", "A", "a"))
    g.add_production("A", ("b", "a"))
    g.add_production("A", ("b",))

    res = replaceTerminals(g)
    assert isinstance(res, ReplaceTerminalsResult)
    assert isinstance(res.log, TerminalStepLog)

    # Tái sử dụng biến cho 'a' -> chỉ tạo 1 biến cho 'a' và 1 biến cho 'b'
    assert set(res.terminal_map.keys()) == {"a", "b"}
    t_a = res.terminal_map["a"]
    t_b = res.terminal_map["b"]
    assert t_a != t_b

    assert (t_a, "A", t_a) in res.grammar.get_productions("S")
    assert (t_b, t_a) in res.grammar.get_productions("A")
    # Luật độ dài 1 A -> b được giữ nguyên
    assert ("b",) in res.grammar.get_productions("A")
    assert ("a",) in res.grammar.get_productions(t_a)
    assert ("b",) in res.grammar.get_productions(t_b)


def test_replace_terminals_name_collision():
    """Trường hợp tên biến trung gian dự kiến (T_A) đã tồn tại trong grammar."""
    g = Grammar(variables={"S", "T_A"}, terminals={"a"}, start_symbol="S")
    g.add_production("S", ("a", "T_A"))
    g.add_production("T_A", ("a",))

    res = replaceTerminals(g)
    t_a = res.terminal_map["a"]

    assert t_a != "T_A"
    assert t_a not in {"S", "T_A"}
    assert (t_a, "T_A") in res.grammar.get_productions("S")
    assert ("a",) in res.grammar.get_productions(t_a)


def test_replace_terminals_multichar_and_symbols():
    """Hỗ trợ terminal nhiều ký tự (id, num) và ký tự đặc biệt (+)."""
    g = Grammar(variables={"E"}, terminals={"id", "+"}, start_symbol="E")
    g.add_production("E", ("E", "+", "id"))
    g.add_production("E", ("id",))

    res = replaceTerminals(g)
    assert set(res.terminal_map.keys()) == {"+", "id"}
    for term, var in res.terminal_map.items():
        assert (term,) in res.grammar.get_productions(var)
    # Luật đơn vị/terminal dài 1 giữ nguyên
    assert ("id",) in res.grammar.get_productions("E")


def test_binarize_long_production():
    """Nhị phân hóa luật dài > 2 ký hiệu thành chuỗi luật nhị phân."""
    g = Grammar(
        variables={"S", "A", "B", "C", "D"},
        terminals={"a", "b", "c", "d"},
        start_symbol="S",
    )
    g.add_production("S", ("A", "B", "C", "D"))
    g.add_production("A", ("a",))
    g.add_production("B", ("b",))
    g.add_production("C", ("c",))
    g.add_production("D", ("d",))

    res = binarize(g)
    assert isinstance(res, BinarizeResult)
    assert isinstance(res.log, BinarizeStepLog)
    assert len(res.log.new_variables) == 2

    _assert_valid_cnf(res.grammar)
    assert _derive_bounded_language(res.grammar) == {("a", "b", "c", "d")}


def test_binarize_name_collision_with_existing_b1_b2():
    """Trường hợp tên biến trung gian dự kiến B1, B2 đã tồn tại."""
    g = Grammar(
        variables={"S", "A", "B1", "B2"},
        terminals={"a", "b", "c"},
        start_symbol="S",
    )
    g.add_production("S", ("A", "B1", "B2"))
    g.add_production("A", ("a",))
    g.add_production("B1", ("b",))
    g.add_production("B2", ("c",))

    res = binarize(g)
    created = res.log.new_variables
    assert len(created) == 1
    assert created[0] not in {"S", "A", "B1", "B2"}

    _assert_valid_cnf(res.grammar)
    assert _derive_bounded_language(res.grammar) == {("a", "b", "c")}


def test_already_cnf_grammar_unchanged():
    """Grammar đã đúng chuẩn CNF không bị tạo thêm biến hay đổi luật."""
    g = Grammar(variables={"S", "A", "B"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("A", "B"))
    g.add_production("S", ("a",))
    g.add_production("A", ("a",))
    g.add_production("B", ("b",))

    t_res = replaceTerminals(g)
    b_res = binarize(t_res.grammar)

    assert t_res.terminal_map == {}
    assert t_res.grammar.to_dict() == g.to_dict()
    assert b_res.log.new_variables == []
    assert b_res.grammar.to_dict() == g.to_dict()


def test_small_grammar_with_epsilon():
    """Grammar nhỏ chỉ có S -> a | ε giữ nguyên hoàn toàn."""
    g = Grammar(variables={"S"}, terminals={"a"}, start_symbol="S")
    g.add_production("S", ("a",))
    g.add_production("S", EPSILON)

    t_res = replaceTerminals(g)
    b_res = binarize(t_res.grammar)

    assert t_res.grammar.to_dict() == g.to_dict()
    assert b_res.grammar.to_dict() == g.to_dict()
    _assert_valid_cnf(b_res.grammar)


def test_immutability_and_idempotence():
    """Kiểm tra immutability và tính lũy đẳng (idempotence) cho cả hai hàm."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("a", "A", "b", "a"))
    g.add_production("A", ("a",))

    original_snapshot = g.to_dict()

    t1 = replaceTerminals(g)
    assert g.to_dict() == original_snapshot
    t2 = replaceTerminals(t1.grammar)
    assert t2.grammar.to_dict() == t1.grammar.to_dict()

    t1_snapshot = t1.grammar.to_dict()
    b1 = binarize(t1.grammar)
    assert t1.grammar.to_dict() == t1_snapshot
    b2 = binarize(b1.grammar)
    assert b2.grammar.to_dict() == b1.grammar.to_dict()


@pytest.mark.parametrize("bad_input", [None, "S -> a B", 123, []])
def test_invalid_input_raises_type_error(bad_input):
    """Kiểm tra ném TypeError khi đầu vào không phải đối tượng Grammar."""
    with pytest.raises(TypeError):
        replaceTerminals(bad_input)
    with pytest.raises(TypeError):
        binarize(bad_input)


def test_undeclared_rhs_symbol_raises_value_error():
    """Báo lỗi ValueError nếu vế phải chứa ký hiệu chưa khai báo trong variables hoặc terminals."""
    g = Grammar(variables={"S"}, terminals={"a"}, start_symbol="S")
    g.add_production("S", ("a", "z"))

    with pytest.raises(ValueError, match="chưa được khai báo"):
        replaceTerminals(g)

    with pytest.raises(ValueError, match="chưa được khai báo"):
        binarize(g)


def test_detailed_logs_and_json_serialization():
    """Kiểm tra chi tiết grammar_before, grammar_after, added/removed rules, terminal_map và JSON."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("a", "A", "b"))
    g.add_production("A", ("a",))

    t_res = replaceTerminals(g)
    t_dict = t_res.to_dict()
    t_log = t_dict["log"]

    assert t_log["grammar_before"] == g.to_dict()
    assert t_log["grammar_after"] == t_res.grammar.to_dict()
    assert t_log["terminal_map"] == {"a": "T_A", "b": "T_B"}
    assert any(r["rule"] == "S -> a A b" for r in t_log["removed_rules"])
    assert any(r["rule"] == "T_A -> a" for r in t_log["added_rules"])
    assert any(r["rule"] == "S -> T_A A T_B" for r in t_log["added_rules"])

    b_res = binarize(t_res.grammar)
    b_dict = b_res.to_dict()
    b_log = b_dict["log"]

    assert b_log["grammar_before"] == t_res.grammar.to_dict()
    assert b_log["grammar_after"] == b_res.grammar.to_dict()
    assert any(r["rule"] == "S -> T_A A T_B" for r in b_log["removed_rules"])
    assert any(r["rule"] == "S -> T_A B1" for r in b_log["added_rules"])
    assert any(r["rule"] == "B1 -> A T_B" for r in b_log["added_rules"])

    # Đảm bảo serialize JSON thành công và không làm biến đổi dữ liệu gốc
    dumped = json.dumps({"replace": t_dict, "binarize": b_dict}, ensure_ascii=False)
    assert isinstance(dumped, str)
    assert t_res.grammar.to_dict() == b_log["grammar_before"]


def test_empty_grammar_and_variables_without_productions():
    """Kiểm tra grammar chỉ có biến V={S, A} và không có luật sinh P={}."""
    g = Grammar(variables={"S", "A"}, terminals=set(), start_symbol="S")
    snapshot = g.to_dict()

    t_res = replaceTerminals(g)
    assert t_res.grammar.variables == {"S", "A"}
    assert t_res.grammar.production_count() == 0
    assert t_res.log.new_variables == []
    assert g.to_dict() == snapshot

    b_res = binarize(t_res.grammar)
    assert b_res.grammar.variables == {"S", "A"}
    assert b_res.grammar.production_count() == 0
    assert b_res.log.new_variables == []
    assert g.to_dict() == snapshot


def test_multiple_long_rules_shared_terminals_and_unique_binarize_vars():
    """Nhiều luật dài cùng grammar: tái sử dụng biến terminal và sinh biến B_i không trùng."""
    g = Grammar(
        variables={"S", "A", "B", "C", "D"},
        terminals={"a", "b", "c"},
        start_symbol="S",
    )
    g.add_production("S", ("a", "A", "B", "c"))
    g.add_production("A", ("a", "B", "C"))
    g.add_production("B", ("b", "C", "D"))
    g.add_production("C", ("c",))
    g.add_production("D", ("a",))

    t_res = replaceTerminals(g)
    assert set(t_res.terminal_map.keys()) == {"a", "b", "c"}
    assert len(t_res.log.new_variables) == 3

    b_res = binarize(t_res.grammar)
    # Tổng số biến B_i không trùng nhau
    assert len(b_res.log.new_variables) == len(set(b_res.log.new_variables))
    assert len(b_res.log.new_variables) == 4  # S (2 biến) + A (1 biến) + B (1 biến)

    _assert_valid_cnf(b_res.grammar)


def test_special_terminals_collision_t_sym():
    """Hai terminal đặc biệt (+ và *) cùng tạo base T_SYM phải sinh T_SYM và T_SYM_1."""
    g = Grammar(variables={"S", "A"}, terminals={"+", "*", "a"}, start_symbol="S")
    g.add_production("S", ("+", "A", "*"))
    g.add_production("A", ("a",))

    res = replaceTerminals(g)
    assert set(res.terminal_map.keys()) == {"+", "*"}
    v_plus = res.terminal_map["+"]
    v_star = res.terminal_map["*"]
    assert v_plus != v_star
    assert {v_plus, v_star} == {"T_SYM", "T_SYM_1"}
    assert ("+",) in res.grammar.get_productions(v_plus)
    assert ("*",) in res.grammar.get_productions(v_star)


def test_aliases_and_json_logs():
    """Kiểm tra alias và khả năng serialize log sang JSON dict."""
    g = Grammar(variables={"S", "A"}, terminals={"a", "b"}, start_symbol="S")
    g.add_production("S", ("a", "A", "b"))
    g.add_production("A", ("a",))

    r1 = replace_terminals(g)
    r2 = replaceTerminals(g)
    assert r1.to_dict() == r2.to_dict()

    b1 = binarize_productions(r1.grammar)
    b2 = binarize(r2.grammar)
    assert b1.to_dict() == b2.to_dict()

    b_dict = b1.to_dict()
    assert b_dict["log"]["step"] == "binarize"
    assert b_dict["log"]["rule_count_after"] >= b_dict["log"]["rule_count_before"]


@pytest.mark.parametrize(
    "grammar_text",
    [
        "S -> a S b | a b",
        "S -> a A b c | ε\nA -> B | a\nB -> b",
        "E -> E p T | T\nT -> T m id | id",
    ],
)
def test_full_cnf_pipeline_integration(grammar_text):
    """Tích hợp toàn bộ pipeline CFG -> CNF: T02 -> T04 -> T06 -> T07 -> T08."""
    parsed = parseGrammar(grammar_text)
    assert parsed.success and parsed.grammar is not None

    before_lang = _derive_bounded_language(parsed.grammar)

    eps_res = removeEpsilon(parsed.grammar)
    unit_res = removeUnit(eps_res.grammar)
    unit_grammar = unit_res.grammar if hasattr(unit_res, "grammar") else unit_res[0]
    useless_res = removeUseless(unit_grammar)
    term_res = replaceTerminals(useless_res.grammar)
    cnf_res = binarize(term_res.grammar)

    _assert_valid_cnf(cnf_res.grammar)
    after_lang = _derive_bounded_language(cnf_res.grammar, max_steps=20)
    assert after_lang == before_lang
