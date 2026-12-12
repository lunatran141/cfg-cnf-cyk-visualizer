# T22 - Test Runner Report

- Status: **PASS**
- Generated: 2026-12-12T13:45:43.614390+00:00
- Runs: 3

## Environment

| Property | Value |
|---|---|
| platform | Windows-10-10.0.26300-SP0 |
| python | 3.11.9 |
| python_executable | D:\NNHT\cfg-cnf-cyk-visualizer\.venv\Scripts\python.exe |
| pytest | pytest 9.2.0 |
| node | v24.20.0 |
| git_commit | 01fe99dd2bad2f7688f9e15d280ede21de4aa8ca |
| git_branch | feature/T22-test-runner |
| git_working_tree | ?? reports/ ?? scripts/run_tests.py ?? tests/fixtures/ ?? tests/test_t22_determinism.py ?? tests/test_t22_matrix.py ?? tests/test_t22_runner.py |
| working_directory | D:\NNHT\cfg-cnf-cyk-visualizer |
| python_hash_seed | default |

## Run 1 - PASS

- Duration: 27.658s

### Engine summary

| Engine | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| JavaScript | 26 | 26 | 0 | 0 | 0 |
| Python | 871 | 871 | 0 | 0 | 0 |

### Module summary

| Module | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| API / Application | 4 | 4 | 0 | 0 | 0 |
| CNF | 323 | 323 | 0 | 0 | 0 |
| CYK | 133 | 133 | 0 | 0 | 0 |
| Integration | 72 | 72 | 0 | 0 | 0 |
| Parse Tree | 46 | 46 | 0 | 0 | 0 |
| Parser | 186 | 186 | 0 | 0 | 0 |
| T22 Determinism / Mutation | 5 | 5 | 0 | 0 | 0 |
| T22 Runner | 25 | 25 | 0 | 0 | 0 |
| T22 Test Matrix | 25 | 25 | 0 | 0 | 0 |
| UI / JavaScript | 78 | 78 | 0 | 0 | 0 |

### Suite execution

| Suite | Status | Exit code | Duration |
|---|---|---:|---:|
| pytest | PASS | 0 | 26.767s |
| tests/test_app_requests.cjs | PASS | 0 | 0.262s |
| tests/test_cyk_table_view.cjs | PASS | 0 | 0.289s |
| tests/test_parse_tree_view.cjs | PASS | 0 | 0.199s |

### T22 test details

| Test | Status | Duration |
|---|---|---:|
| test_cnf_determinism_T22_26 | PASS | 0.010000s |
| test_cyk_determinism_T22_27 | PASS | 0.003000s |
| test_parse_tree_determinism_T22_28 | PASS | 0.003000s |
| test_cross_process_determinism_T22_29 | PASS | 19.714000s |
| test_pipeline_no_mutation_T22_30 | PASS | 0.002000s |
| test_parser[T22-01] | PASS | 0.001000s |
| test_parser[T22-02] | PASS | 0.000000s |
| test_parser[T22-03] | PASS | 0.000000s |
| test_parser[T22-04] | PASS | 0.000000s |
| test_parser[T22-05] | PASS | 0.000000s |
| test_cnf[T22-06] | PASS | 0.001000s |
| test_cnf[T22-07] | PASS | 0.001000s |
| test_cnf[T22-08] | PASS | 0.001000s |
| test_cnf[T22-09] | PASS | 0.001000s |
| test_cnf[T22-10] | PASS | 0.001000s |
| test_cnf[T22-11] | PASS | 0.001000s |
| test_cnf[T22-12] | PASS | 0.001000s |
| test_cnf[T22-13] | PASS | 0.001000s |
| test_cyk[T22-14] | PASS | 0.001000s |
| test_cyk[T22-15] | PASS | 0.001000s |
| test_cyk[T22-16] | PASS | 0.001000s |
| test_cyk[T22-17] | PASS | 0.001000s |
| test_cyk[T22-18] | PASS | 0.001000s |
| test_cyk[T22-19] | PASS | 0.001000s |
| test_cyk[T22-20] | PASS | 0.001000s |
| test_cyk[T22-21] | PASS | 0.001000s |
| test_api[T22-22] | PASS | 0.003000s |
| test_api[T22-23] | PASS | 0.004000s |
| test_api[T22-24] | PASS | 0.004000s |
| test_api[T22-25] | PASS | 0.004000s |
| test_classify_module[R01-parser] | PASS | 0.001000s |
| test_classify_module[R02-cnf] | PASS | 0.001000s |
| test_classify_module[R03-cyk] | PASS | 0.000000s |
| test_classify_module[R04-parse-tree] | PASS | 0.000000s |
| test_classify_module[R05-javascript] | PASS | 0.000000s |
| test_classify_module[R06-integration] | PASS | 0.000000s |
| test_classify_module[R07-t22-matrix] | PASS | 0.000000s |
| test_classify_module[R08-determinism] | PASS | 0.000000s |
| test_read_status[R09-pass] | PASS | 0.009000s |
| test_read_status[R10-fail] | PASS | 0.006000s |
| test_read_status[R11-error] | PASS | 0.004000s |
| test_read_status[R12-skip] | PASS | 0.007000s |
| test_node_failure_attribute_R13 | PASS | 0.006000s |
| test_invalid_xml_R14 | PASS | 0.005000s |
| test_empty_xml_R15 | PASS | 0.005000s |
| test_successful_suite_R16 | PASS | 0.004000s |
| test_failed_test_with_zero_exit_R17 | PASS | 0.005000s |
| test_nonzero_exit_with_passed_xml_R18 | PASS | 0.004000s |
| test_missing_report_R19 | PASS | 0.002000s |
| test_missing_node_R20 | PASS | 0.003000s |
| test_process_timeout_R21 | PASS | 0.006000s |
| test_missing_executable_R22 | PASS | 0.035000s |
| test_result_counts_R23 | PASS | 0.001000s |
| test_write_reports_R24 | PASS | 0.014000s |
| test_run_all_propagates_failure_R25 | PASS | 0.005000s |

### Errors and non-passing tests

No failed, errored or skipped tests.

## Run 2 - PASS

- Duration: 24.758s

### Engine summary

| Engine | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| JavaScript | 26 | 26 | 0 | 0 | 0 |
| Python | 871 | 871 | 0 | 0 | 0 |

### Module summary

| Module | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| API / Application | 4 | 4 | 0 | 0 | 0 |
| CNF | 323 | 323 | 0 | 0 | 0 |
| CYK | 133 | 133 | 0 | 0 | 0 |
| Integration | 72 | 72 | 0 | 0 | 0 |
| Parse Tree | 46 | 46 | 0 | 0 | 0 |
| Parser | 186 | 186 | 0 | 0 | 0 |
| T22 Determinism / Mutation | 5 | 5 | 0 | 0 | 0 |
| T22 Runner | 25 | 25 | 0 | 0 | 0 |
| T22 Test Matrix | 25 | 25 | 0 | 0 | 0 |
| UI / JavaScript | 78 | 78 | 0 | 0 | 0 |

### Suite execution

| Suite | Status | Exit code | Duration |
|---|---|---:|---:|
| pytest | PASS | 0 | 23.858s |
| tests/test_app_requests.cjs | PASS | 0 | 0.201s |
| tests/test_cyk_table_view.cjs | PASS | 0 | 0.286s |
| tests/test_parse_tree_view.cjs | PASS | 0 | 0.303s |

### T22 test details

| Test | Status | Duration |
|---|---|---:|
| test_cnf_determinism_T22_26 | PASS | 0.007000s |
| test_cyk_determinism_T22_27 | PASS | 0.003000s |
| test_parse_tree_determinism_T22_28 | PASS | 0.003000s |
| test_cross_process_determinism_T22_29 | PASS | 18.430000s |
| test_pipeline_no_mutation_T22_30 | PASS | 0.004000s |
| test_parser[T22-01] | PASS | 0.001000s |
| test_parser[T22-02] | PASS | 0.001000s |
| test_parser[T22-03] | PASS | 0.001000s |
| test_parser[T22-04] | PASS | 0.000000s |
| test_parser[T22-05] | PASS | 0.000000s |
| test_cnf[T22-06] | PASS | 0.001000s |
| test_cnf[T22-07] | PASS | 0.002000s |
| test_cnf[T22-08] | PASS | 0.001000s |
| test_cnf[T22-09] | PASS | 0.001000s |
| test_cnf[T22-10] | PASS | 0.001000s |
| test_cnf[T22-11] | PASS | 0.001000s |
| test_cnf[T22-12] | PASS | 0.001000s |
| test_cnf[T22-13] | PASS | 0.001000s |
| test_cyk[T22-14] | PASS | 0.001000s |
| test_cyk[T22-15] | PASS | 0.001000s |
| test_cyk[T22-16] | PASS | 0.001000s |
| test_cyk[T22-17] | PASS | 0.001000s |
| test_cyk[T22-18] | PASS | 0.001000s |
| test_cyk[T22-19] | PASS | 0.001000s |
| test_cyk[T22-20] | PASS | 0.001000s |
| test_cyk[T22-21] | PASS | 0.001000s |
| test_api[T22-22] | PASS | 0.003000s |
| test_api[T22-23] | PASS | 0.004000s |
| test_api[T22-24] | PASS | 0.005000s |
| test_api[T22-25] | PASS | 0.004000s |
| test_classify_module[R01-parser] | PASS | 0.000000s |
| test_classify_module[R02-cnf] | PASS | 0.000000s |
| test_classify_module[R03-cyk] | PASS | 0.000000s |
| test_classify_module[R04-parse-tree] | PASS | 0.000000s |
| test_classify_module[R05-javascript] | PASS | 0.000000s |
| test_classify_module[R06-integration] | PASS | 0.000000s |
| test_classify_module[R07-t22-matrix] | PASS | 0.000000s |
| test_classify_module[R08-determinism] | PASS | 0.000000s |
| test_read_status[R09-pass] | PASS | 0.005000s |
| test_read_status[R10-fail] | PASS | 0.005000s |
| test_read_status[R11-error] | PASS | 0.004000s |
| test_read_status[R12-skip] | PASS | 0.004000s |
| test_node_failure_attribute_R13 | PASS | 0.004000s |
| test_invalid_xml_R14 | PASS | 0.005000s |
| test_empty_xml_R15 | PASS | 0.004000s |
| test_successful_suite_R16 | PASS | 0.005000s |
| test_failed_test_with_zero_exit_R17 | PASS | 0.005000s |
| test_nonzero_exit_with_passed_xml_R18 | PASS | 0.005000s |
| test_missing_report_R19 | PASS | 0.002000s |
| test_missing_node_R20 | PASS | 0.002000s |
| test_process_timeout_R21 | PASS | 0.006000s |
| test_missing_executable_R22 | PASS | 0.149000s |
| test_result_counts_R23 | PASS | 0.001000s |
| test_write_reports_R24 | PASS | 0.013000s |
| test_run_all_propagates_failure_R25 | PASS | 0.004000s |

### Errors and non-passing tests

No failed, errored or skipped tests.

## Run 3 - PASS

- Duration: 25.212s

### Engine summary

| Engine | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| JavaScript | 26 | 26 | 0 | 0 | 0 |
| Python | 871 | 871 | 0 | 0 | 0 |

### Module summary

| Module | Total | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| API / Application | 4 | 4 | 0 | 0 | 0 |
| CNF | 323 | 323 | 0 | 0 | 0 |
| CYK | 133 | 133 | 0 | 0 | 0 |
| Integration | 72 | 72 | 0 | 0 | 0 |
| Parse Tree | 46 | 46 | 0 | 0 | 0 |
| Parser | 186 | 186 | 0 | 0 | 0 |
| T22 Determinism / Mutation | 5 | 5 | 0 | 0 | 0 |
| T22 Runner | 25 | 25 | 0 | 0 | 0 |
| T22 Test Matrix | 25 | 25 | 0 | 0 | 0 |
| UI / JavaScript | 78 | 78 | 0 | 0 | 0 |

### Suite execution

| Suite | Status | Exit code | Duration |
|---|---|---:|---:|
| pytest | PASS | 0 | 24.211s |
| tests/test_app_requests.cjs | PASS | 0 | 0.227s |
| tests/test_cyk_table_view.cjs | PASS | 0 | 0.385s |
| tests/test_parse_tree_view.cjs | PASS | 0 | 0.236s |

### T22 test details

| Test | Status | Duration |
|---|---|---:|
| test_cnf_determinism_T22_26 | PASS | 0.009000s |
| test_cyk_determinism_T22_27 | PASS | 0.003000s |
| test_parse_tree_determinism_T22_28 | PASS | 0.003000s |
| test_cross_process_determinism_T22_29 | PASS | 18.868000s |
| test_pipeline_no_mutation_T22_30 | PASS | 0.004000s |
| test_parser[T22-01] | PASS | 0.001000s |
| test_parser[T22-02] | PASS | 0.000000s |
| test_parser[T22-03] | PASS | 0.000000s |
| test_parser[T22-04] | PASS | 0.001000s |
| test_parser[T22-05] | PASS | 0.000000s |
| test_cnf[T22-06] | PASS | 0.001000s |
| test_cnf[T22-07] | PASS | 0.001000s |
| test_cnf[T22-08] | PASS | 0.001000s |
| test_cnf[T22-09] | PASS | 0.001000s |
| test_cnf[T22-10] | PASS | 0.001000s |
| test_cnf[T22-11] | PASS | 0.001000s |
| test_cnf[T22-12] | PASS | 0.001000s |
| test_cnf[T22-13] | PASS | 0.001000s |
| test_cyk[T22-14] | PASS | 0.001000s |
| test_cyk[T22-15] | PASS | 0.001000s |
| test_cyk[T22-16] | PASS | 0.001000s |
| test_cyk[T22-17] | PASS | 0.001000s |
| test_cyk[T22-18] | PASS | 0.001000s |
| test_cyk[T22-19] | PASS | 0.001000s |
| test_cyk[T22-20] | PASS | 0.001000s |
| test_cyk[T22-21] | PASS | 0.001000s |
| test_api[T22-22] | PASS | 0.003000s |
| test_api[T22-23] | PASS | 0.005000s |
| test_api[T22-24] | PASS | 0.004000s |
| test_api[T22-25] | PASS | 0.004000s |
| test_classify_module[R01-parser] | PASS | 0.000000s |
| test_classify_module[R02-cnf] | PASS | 0.001000s |
| test_classify_module[R03-cyk] | PASS | 0.000000s |
| test_classify_module[R04-parse-tree] | PASS | 0.000000s |
| test_classify_module[R05-javascript] | PASS | 0.000000s |
| test_classify_module[R06-integration] | PASS | 0.000000s |
| test_classify_module[R07-t22-matrix] | PASS | 0.000000s |
| test_classify_module[R08-determinism] | PASS | 0.000000s |
| test_read_status[R09-pass] | PASS | 0.005000s |
| test_read_status[R10-fail] | PASS | 0.005000s |
| test_read_status[R11-error] | PASS | 0.005000s |
| test_read_status[R12-skip] | PASS | 0.004000s |
| test_node_failure_attribute_R13 | PASS | 0.004000s |
| test_invalid_xml_R14 | PASS | 0.005000s |
| test_empty_xml_R15 | PASS | 0.004000s |
| test_successful_suite_R16 | PASS | 0.004000s |
| test_failed_test_with_zero_exit_R17 | PASS | 0.005000s |
| test_nonzero_exit_with_passed_xml_R18 | PASS | 0.005000s |
| test_missing_report_R19 | PASS | 0.002000s |
| test_missing_node_R20 | PASS | 0.003000s |
| test_process_timeout_R21 | PASS | 0.005000s |
| test_missing_executable_R22 | PASS | 0.035000s |
| test_result_counts_R23 | PASS | 0.001000s |
| test_write_reports_R24 | PASS | 0.013000s |
| test_run_all_propagates_failure_R25 | PASS | 0.005000s |

### Errors and non-passing tests

No failed, errored or skipped tests.

## Notes

- JSON contains all individual test results.
- XML and logs preserve raw test evidence.
- Python tests may invoke JavaScript tests internally.
- Engine counts are reported separately.
- Repeated runs are not independent unique test cases.
