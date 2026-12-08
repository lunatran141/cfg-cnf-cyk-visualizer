"""Các module thuật toán chuyển đổi CFG sang dạng chuẩn Chomsky (CNF)."""

from app.algorithms.cnf.remove_epsilon import (
    EpsilonStepLog,
    RemoveEpsilonResult,
    RuleChange,
    addFreshStart,
    find_nullable_variables,
    generate_fresh_start_symbol,
    removeEpsilon,
)
from app.algorithms.cnf.remove_unit import (
    RemoveUnitResult,
    UnitStepLog,
    build_unit_graph,
    compute_unit_closures,
    detect_unit_cycles,
    is_unit_production,
    remove_unit_productions,
    removeUnit,
)

from app.algorithms.cnf.remove_useless import (
    UselessRuleChange,
    UselessStepLog,
    RemoveUselessResult,
    find_generating_variables,
    remove_non_generating,
    find_reachable_symbols,
    remove_unreachable,
    removeUseless,
    remove_useless_symbols,
)
from app.algorithms.cnf.binarize import (
    BinarizeResult,
    BinarizeRuleChange,
    BinarizeStepLog,
    ReplaceTerminalsResult,
    TerminalStepLog,
    binarize,
    binarize_productions,
    replaceTerminals,
    replace_terminals,
)
from app.algorithms.cnf.validate_cnf import (
    CNFRuleCheck,
    CNFViolation,
    CNFViolationCode,
    ValidateCNFResult,
    validate_cnf,
    validateCNF,
)

__all__ = [
    # T04 - Remove Epsilon Productions
    "EpsilonStepLog",
    "RemoveEpsilonResult",
    "RuleChange",
    "addFreshStart",
    "find_nullable_variables",
    "generate_fresh_start_symbol",
    "removeEpsilon",

    # T06 - Remove Unit Productions
    "RemoveUnitResult",
    "UnitStepLog",
    "build_unit_graph",
    "compute_unit_closures",
    "detect_unit_cycles",
    "is_unit_production",
    "remove_unit_productions",
    "removeUnit",

    # T07 - Remove Useless Symbols
    "UselessRuleChange",
    "UselessStepLog",
    "RemoveUselessResult",
    "find_generating_variables",
    "remove_non_generating",
    "find_reachable_symbols",
    "remove_unreachable",
    "removeUseless",
    "remove_useless_symbols",

    # T08 - Replace Terminals & Binarization
    "BinarizeResult",
    "BinarizeRuleChange",
    "BinarizeStepLog",
    "ReplaceTerminalsResult",
    "TerminalStepLog",
    "binarize",
    "binarize_productions",
    "replaceTerminals",
    "replace_terminals",

    # T09 - CNF Validator
    "CNFRuleCheck",
    "CNFViolation",
    "CNFViolationCode",
    "ValidateCNFResult",
    "validate_cnf",
    "validateCNF",
]