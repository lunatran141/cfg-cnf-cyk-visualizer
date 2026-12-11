# T12 - Log và Chẩn đoán từng bước cho Pipeline CFG → CNF (`cnf_diagnostics`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T12 |
| Người thực hiện | Phạm Đăng Khôi - TV2 |
| Nhóm công việc | Thuật toán / Diagnostics (CFG -> CNF) |
| Module / hàm chính | `app/algorithms/cnf/diagnostics.py`: `DiagnosticRuleChange`, `CNFStepDiagnostic`, `CNFPipelineTrace`, `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`, `run_cnf_pipeline_with_trace` (`traceCNFPipeline`), `convert_cfg_text_to_cnf_with_trace` |
| Nhánh GitHub | `feature/T12-cnf-diagnostics` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Đầu ra bàn giao | Module trace & diagnostics, bộ test bất biến input (snapshot/`deepcopy`), ví dụ log JSON thực tế và tài liệu `.md` nêu hạn chế |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Thiết kế **cấu trúc log và chẩn đoán thống nhất** cho mọi bước trong chuỗi chuyển đổi CFG → CNF gồm: văn phạm đầu vào (`input_grammar`), văn phạm đầu ra (`output_grammar`), số luật trước/sau (`rule_count_before`, `rule_count_after`, `rule_delta`), danh sách luật thêm/xóa kèm nguyên nhân (`added_rules`, `removed_rules`), cảnh báo (`warnings`), vi phạm (`violations`) và metadata chuyên biệt của từng bước (`details`).
- Gắn lớp chẩn đoán thống nhất vào `removeEpsilon`, `removeUnit`, `removeUseless`, `replaceTerminals`, `binarize` và `validateCNF` theo kiến trúc **adapter không xâm lấn** (không phá vỡ chữ ký hay kết quả hiện tại của các module T04–T11).
- Đảm bảo và **chứng minh tự động bằng snapshot / `copy.deepcopy`** rằng không có hàm nào trong chuỗi chuyển đổi làm biến đổi trực tiếp đối tượng `Grammar` đầu vào, đồng thời cô lập hoàn toàn bản snapshot trong log khỏi các thao tác sửa đổi trên `output_grammar` sau khi chạy.
- Kiểm thử đủ các kịch bản: văn phạm hợp lệ, văn phạm lỗi (cả lỗi cú pháp văn bản lẫn lỗi cấu trúc `Grammar`), bước không thay đổi (`unchanged`) và toàn bộ pipeline nối tiếp sang `buildCNFIndex` (T11).

### 2.2. Phạm vi

- **Trong phạm vi T12:** Cài đặt [diagnostics.py](../../../app/algorithms/cnf/diagnostics.py), re-export trong [`__init__.py`](../../../app/algorithms/cnf/__init__.py), viết 46 test tự động trong [test_cnf_diagnostics.py](../../../tests/test_cnf_diagnostics.py) và biên soạn tài liệu này.
- **Ngoài phạm vi T12:** Không sửa đổi logic thuật toán gốc của T02–T11 và không sửa `app/routes.py` (giữ ranh giới sạch với T10 và phần tích hợp cuối T21A).

---

## 3. Thiết kế cấu trúc Log & Diagnostics thống nhất

### 3.1. Vì sao cần lớp chuẩn hóa ở T12?

Trước T12, các module T04–T09 trả về cấu trúc log chưa đồng nhất giữa các thành viên:
- `EpsilonStepLog` (T04) chưa có snapshot `grammar_before`/`grammar_after`.
- `UnitStepLog` (T06) dùng tên trường `initial_production_count`/`final_production_count`, tách `original_unit_rules` và `added_productions` (chưa có danh sách `RuleChange` kèm nguyên nhân `reason` thống nhất và chưa có trường `warnings`).
- `UselessStepLog` (T07) chỉ có `removed_rules` (kèm `phase`), không có `added_rules`.
- `TerminalStepLog` và `BinarizeStepLog` (T08) chưa có trường `warnings`.
- `ValidateCNFResult` (T09) chỉ kiểm tra dạng chuẩn và trả `violations` / `summary`.

Module `diagnostics.py` chuẩn hóa toàn bộ 6 bước về chung một lược đồ JSON duy nhất:

| Lớp | Trường chính | Vai trò |
|---|---|---|
| `DiagnosticRuleChange` (`frozen=True`) | `action` (`added`/`removed`), `lhs`, `rhs`, `reason`, `to_dict()` (gồm chuỗi `rule`) | Mô tả rõ luật nào vừa được thêm hoặc xóa và nguyên nhân cụ thể ở mọi bước (kể cả tự sinh `reason` cho `removeUnit`). |
| `CNFStepDiagnostic` | `step`, `title`, `status` (`changed`/`unchanged`/`passed`/`failed`), `changed`, `input_grammar`, `output_grammar`, `rule_count_before`, `rule_count_after`, `rule_delta`, `added_rules`, `removed_rules`, `warnings`, `violations`, `summary`, `details` | Log chuẩn cho 1 bước; snapshot `input_grammar`/`output_grammar` được sao chép độc lập qua `.to_dict()`. |
| `CNFPipelineTrace` | `success`, `is_cnf`, `input_grammar`, `output_grammar`, `total_rules_before`, `total_rules_after`, `total_added_rules`, `total_removed_rules`, `steps`, `warnings`, `errors`, `validation` | Tổng hợp toàn bộ pipeline CFG → CNF, sẵn sàng xuất JSON cho API/UI. |

### 3.2. Danh sách API công khai

- **6 wrapper từng bước:** `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`.
- **2 hàm chạy toàn pipeline:**
  - `run_cnf_pipeline_with_trace(grammar)` (alias `traceCNFPipeline`): kiểm tra đầu vào `Grammar` (`TypeError` nếu sai kiểu), kiểm tra tiền điều kiện CFG (`_check_cfg_preconditions`: `start_symbol` hợp lệ và $V \cap \Sigma = \emptyset$), chạy lần lượt 5 bước biến đổi + `validateCNF`. Nếu bước biến đổi phát sinh `ValueError` hoặc kiểm chứng cuối thất bại, hàm ghi `status="failed"` và trả đầy đủ `errors` + log các bước trước đó thay vì crash.
  - `convert_cfg_text_to_cnf_with_trace(text, start_symbol=None)`: gọi `parseGrammar` trước; nếu lỗi cú pháp trả ngay `CNFPipelineTrace(success=False, is_cnf=False, steps=[], errors=[...])` kèm đủ số dòng/cột và gợi ý sửa từ T03.

### 3.3. Đảm bảo bất biến đầu vào (*Immutability*) và tính xác định (*Determinism*)

- Trước khi gọi hàm lõi của từng bước, wrapper chụp snapshot `grammar.to_dict()` và `grammar.production_count()`.
- Mọi hàm lõi T04–T09 và T11 đều tạo `Grammar` mới thay vì sửa trực tiếp `grammar` đầu vào.
- Trong `to_dict()` của `CNFStepDiagnostic` và `CNFPipelineTrace`, các cấu trúc lồng nhau (`input_grammar`, `output_grammar`, `details`, `violations`, `errors`) đều được sao chép sâu (`copy.deepcopy`), đảm bảo bên gọi sửa dữ liệu trả về không làm biến dạng log gốc.
- Toàn bộ `added_rules`, `removed_rules` được sắp theo `(lhs, rhs, action, reason)` nên chạy lặp nhiều lần luôn cho ra JSON giống nhau tuyệt đối.

---

## 4. Ví dụ Log JSON thực tế

### 4.1. Văn phạm hợp lệ đi qua đủ 6 bước

Đầu vào:
```text
S -> a A b | B | ε
A -> a
B -> C
C -> c
```

Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:

```json
{
  "success": true,
  "is_cnf": true,
  "total_rules_before": 6,
  "total_rules_after": 7,
  "total_added_rules": 11,
  "total_removed_rules": 10,
  "steps": [
    {
      "step": "remove_epsilon",
      "status": "changed",
      "rule_count_before": 6,
      "rule_count_after": 7,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "S0", "rhs": [], "rule": "S0 -> ε", "reason": "Giữ lại S0 -> ε để bảo toàn chuỗi rỗng ε ∈ L(G)."},
        {"action": "added", "lhs": "S0", "rhs": ["S"], "rule": "S0 -> S", "reason": "Thêm luật cho ký hiệu bắt đầu mới: Ký hiệu bắt đầu S có thể sinh chuỗi rỗng ε."}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S", "rhs": [], "rule": "S -> ε", "reason": "Loại bỏ luật sinh ε: S -> ε"}
      ],
      "warnings": [],
      "summary": "Loại bỏ 1 luật ε, thêm 2 luật thay thế (số luật: 6 -> 7)."
    },
    {
      "step": "remove_unit",
      "status": "changed",
      "rule_count_before": 7,
      "rule_count_after": 8,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "B", "rhs": ["c"], "rule": "B -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(B) = {B, C}."},
        {"action": "added", "lhs": "S", "rhs": ["c"], "rule": "S -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S) = {B, C, S}."},
        {"action": "added", "lhs": "S0", "rhs": ["a", "A", "b"], "rule": "S0 -> a A b", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S0) = {B, C, S, S0}."},
        {"action": "added", "lhs": "S0", "rhs": ["c"], "rule": "S0 -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S0) = {B, C, S, S0}."}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "B", "rhs": ["C"], "rule": "B -> C", "reason": "Loại bỏ luật đơn vị B -> C sau khi thay bằng các luật không đơn vị từ unit-closure."},
        {"action": "removed", "lhs": "S", "rhs": ["B"], "rule": "S -> B", "reason": "Loại bỏ luật đơn vị S -> B sau khi thay bằng các luật không đơn vị từ unit-closure."},
        {"action": "removed", "lhs": "S0", "rhs": ["S"], "rule": "S0 -> S", "reason": "Loại bỏ luật đơn vị S0 -> S sau khi thay bằng các luật không đơn vị từ unit-closure."}
      ],
      "warnings": [],
      "summary": "Loại bỏ 3 luật đơn vị, bổ sung 4 luật kế thừa (số luật: 7 -> 8)."
    },
    {
      "step": "remove_useless",
      "status": "changed",
      "rule_count_before": 8,
      "rule_count_after": 4,
      "rule_delta": -4,
      "added_rules": [],
      "removed_rules": [
        {"action": "removed", "lhs": "B", "rhs": ["c"], "rule": "B -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "C", "rhs": ["c"], "rule": "C -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "S", "rhs": ["a", "A", "b"], "rule": "S -> a A b", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "S", "rhs": ["c"], "rule": "S -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."}
      ],
      "warnings": [],
      "summary": "Loại bỏ 3 biến, 0 terminal và 4 luật vô ích (số luật: 8 -> 4)."
    },
    {
      "step": "replace_terminals",
      "status": "changed",
      "rule_count_before": 4,
      "rule_count_after": 6,
      "rule_delta": 2,
      "added_rules": [
        {"action": "added", "lhs": "S0", "rhs": ["T_A", "A", "T_B"], "rule": "S0 -> T_A A T_B", "reason": "Thay thế từ luật gốc S0 -> a A b"},
        {"action": "added", "lhs": "T_A", "rhs": ["a"], "rule": "T_A -> a", "reason": "Tạo biến trung gian T_A cho terminal 'a'"},
        {"action": "added", "lhs": "T_B", "rhs": ["b"], "rule": "T_B -> b", "reason": "Tạo biến trung gian T_B cho terminal 'b'"}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S0", "rhs": ["a", "A", "b"], "rule": "S0 -> a A b", "reason": "Thay thế terminal trong luật dài"}
      ],
      "warnings": [],
      "summary": "Tạo 2 biến trung gian thay terminal, đổi 1 luật dài (số luật: 4 -> 6)."
    },
    {
      "step": "binarize",
      "status": "changed",
      "rule_count_before": 6,
      "rule_count_after": 7,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "B1", "rhs": ["A", "T_B"], "rule": "B1 -> A T_B", "reason": "Tách nhị phân từ S0 -> T_A A T_B"},
        {"action": "added", "lhs": "S0", "rhs": ["T_A", "B1"], "rule": "S0 -> T_A B1", "reason": "Tách nhị phân từ S0 -> T_A A T_B"}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S0", "rhs": ["T_A", "A", "T_B"], "rule": "S0 -> T_A A T_B", "reason": "Luật có độ dài 3 > 2 cần nhị phân hóa"}
      ],
      "warnings": [],
      "summary": "Tách 1 luật dài bằng 1 biến trung gian (số luật: 6 -> 7)."
    },
    {
      "step": "validate_cnf",
      "status": "passed",
      "rule_count_before": 7,
      "rule_count_after": 7,
      "rule_delta": 0,
      "added_rules": [],
      "removed_rules": [],
      "warnings": [],
      "summary": "Văn phạm đạt dạng chuẩn Chomsky (CNF) với 7 luật sinh hợp lệ."
    }
  ],
  "warnings": [],
  "errors": []
}
```

### 4.2. Văn phạm lỗi cú pháp

Đầu vào `"S -> A B\nA b"` cho kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()`:

```json
{
  "success": false,
  "is_cnf": false,
  "input_grammar": null,
  "output_grammar": null,
  "total_rules_before": 0,
  "total_rules_after": 0,
  "total_added_rules": 0,
  "total_removed_rules": 0,
  "steps": [],
  "warnings": [],
  "errors": [
    {"line": 1, "column": 6, "code": "UNDEFINED_VARIABLE", "content": "S -> A B", "message": "Biến A chưa được khai báo.", "suggestion": "Bổ sung luật sinh cho biến A.", "stage": "parse_grammar"},
    {"line": 1, "column": 8, "code": "UNDEFINED_VARIABLE", "content": "S -> A B", "message": "Biến B chưa được khai báo.", "suggestion": "Bổ sung luật sinh cho biến B.", "stage": "parse_grammar"},
    {"line": 2, "column": 1, "code": "MISSING_ARROW", "content": "A b", "message": "Mỗi dòng phải có đúng một mũi tên.", "suggestion": "Sử dụng dạng S -> a | b.", "stage": "parse_grammar"}
  ],
  "validation": null
}
```

---

## 5. Kiểm thử và kết quả thực tế

### 5.1. Môi trường thực thi

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`

### 5.2. Lệnh chạy kiểm thử

```powershell
# Chạy riêng bộ test T12
.venv\Scripts\python.exe -m pytest tests/test_cnf_diagnostics.py -v

# Chạy toàn bộ bộ test dự án
.venv\Scripts\python.exe -m pytest -v
```

### 5.3. Bảng tổng hợp kết quả toàn dự án

| File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
|---|---|---:|---:|---:|---:|
| `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |
| `tests/test_parser.py` | T02 (TV5) | 46 | 46 | 0 | — |
| `tests/test_parser_errors.py` | T03 (TV5) | 60 | 60 | 0 | — |
| `tests/test_remove_epsilon.py` | T04 (TV2) | 52 | 52 | 0 | — |
| `tests/test_parser_epsilon.py` | T05 (TV2) | 80 | 80 | 0 | — |
| `tests/test_cnf_unit.py` | T06 (TV3) | 20 | 20 | 0 | — |
| `tests/test_remove_useless.py` | T07 (TV5) | 70 | 70 | 0 | — |
| `tests/test_cnf_binarize.py` | T08 (TV3) | 21 | 21 | 0 | — |
| `tests/test_validate_cnf.py` | T09 (TV2) | 53 | 53 | 0 | — |
| `tests/test_tokenizer_cnf_sync.py` | Fix đồng bộ (PR #15, TV2) | 36 | 36 | 0 | — |
| `tests/test_input_ui.py` | T10 (TV3) | 15 | 15 | 0 | — |
| `tests/test_cnf_rule_index.py` | T11 (TV1) | 20 | 20 | 0 | — |
| **`tests/test_cnf_diagnostics.py`** | **T12 (TV2)** | **46** | **46** | **0** | **0.58s** |
| **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T12** | **523** | **523** | **0** | **1.25s** |

> *Ghi chú:* Thời gian chạy trong bảng chỉ mang tính tham khảo. Thời gian chạy phụ thuộc cấu hình máy và môi trường Python.

### 5.4. Ca biên phát hiện và khắc phục trong quá trình kiểm thử T12

Ở lần chạy test đầu tiên, ca `test_overlapping_symbol_sets_fails_validation_in_pipeline` phát hiện rằng với `Grammar` dựng thủ công có $V \cap \Sigma \neq \emptyset$ (`variables={"S", "X"}`, `terminals={"X"}`, `S -> X`), bước `removeUnit` hiểu nhầm `S -> X` là luật đơn vị nên xóa đi, rồi `removeUseless` xóa luôn biến `X`, dẫn tới `validateCNF` ở cuối trả `is_cnf = True` và nuốt mất lỗi đầu vào. Sau khi bổ sung hàm kiểm tra tiền điều kiện `_check_cfg_preconditions` ở đầu `run_cnf_pipeline_with_trace` (kiểm tra $V \cap \Sigma = \emptyset$ và `start_symbol` hợp lệ trước khi biến đổi), pipeline chặn lỗi ngay từ đầu, trả `success = False`, `is_cnf = False` và ghi rõ `OVERLAPPING_SYMBOL_SETS` / `INVALID_START_SYMBOL` trong `errors`.

### 5.5. Ma trận kiểm thử T12 (`tests/test_cnf_diagnostics.py` - 46 test)

| Nhóm kiểm thử | Số test | Kịch bản kiểm chứng | Expected | Actual | Trạng thái |
|---|---:|---|---|---|---|
| `TestInputImmutabilitySnapshots` | 16 | Chụp `copy.deepcopy` + `to_dict()` trước/sau cho 7 hàm lõi (`addFreshStart`, `removeEpsilon`, `removeUnit`, `removeUseless`, `replaceTerminals`, `binarize`, `validateCNF`), `buildCNFIndex` (T11), 6 hàm `trace_*`, toàn pipeline; kiểm tra sửa `output_grammar` không ảnh hưởng input và snapshot trong log | Input bất biến 100%, `output is not input`, snapshot log cô lập | 16/16 khớp | **PASS** |
| `TestStepDiagnostics` | 7 | Kiểm tra chi tiết từng wrapper (`remove_epsilon`, `remove_unit` có chu trình và biến hết luật, `remove_useless` cả 2 pha, `replace_terminals`, `binarize`, `validate_cnf` cả `passed` & `failed`) | Đủ `input_grammar`, `output_grammar`, số luật, `reason`, `warnings`, `details` | 7/7 khớp | **PASS** |
| `TestUnchangedSteps` | 6 | Văn phạm đã đúng CNF qua cả pipeline và qua từng hàm `trace_*` đơn lẻ | `status="unchanged"`, `changed=False`, `rule_delta=0`, không có luật thêm/xóa | 6/6 khớp | **PASS** |
| `TestErrorAndEdgeCaseDiagnostics` | 11 | Text lỗi cú pháp nhiều dòng, text rỗng, input sai kiểu (`None`/`123`/`str`/`dict`), `V ∩ Σ ≠ ∅`, `start_symbol ∉ V`, bắt `ValueError` giữa bước, chu trình ngôn ngữ rỗng, ngôn ngữ chỉ có `ε` | Báo đúng `errors`/`warnings`, `TypeError` cho input sai kiểu, không crash | 11/11 khớp | **PASS** |
| `TestFullPipelineTraceAndContract` | 6 | 4 văn phạm đa dạng (biểu thức số học `+ * ( ) id num`, ngoặc cân bằng, tổng quát, đệ quy chéo) kiểm tra nối `steps[i].output_grammar == steps[i+1].input_grammar`, nối sang `buildCNFIndex`, tiêu đề sạch mã nội bộ, determinism 3 lần, `json.dumps` và alias `traceCNFPipeline` | Đủ 6 bước khớp nhau, `is_cnf=True`, JSON ổn định | 6/6 khớp | **PASS** |

---

## 6. Hạn chế và hướng tích hợp

1. **Chi phí bộ nhớ lưu snapshot ở mỗi bước:** Mỗi `CNFStepDiagnostic` giữ đầy đủ cả `input_grammar` và `output_grammar` dạng `dict` để đảm bảo tính độc lập khi hiển thị/kiểm tra từng bước. Với văn phạm có nhiều biến nullable liên tiếp gây bùng nổ $O(2^k)$ luật, dung lượng JSON trace tăng theo $O(\text{steps} \times |P|_{\max})$. Có thể tối ưu sau bằng cờ tùy chọn chỉ lưu `output_grammar` (vì `steps[i].input_grammar == steps[i-1].output_grammar`).
2. **Chưa đo thời gian chạy từng bước trong trace:** Module tập trung vào chẩn đoán logic và bất biến dữ liệu (để output JSON luôn xác định tuyệt đối khi chạy test lặp lại). Việc đo thời gian thực thi từng bước và tổng số luật trên bộ test lớn thuộc **T23 (Thực nghiệm)**.
3. **Chưa thay thế `_run_cnf_pipeline` trong `app/routes.py`:** Để giữ phạm vi sạch và tránh xung đột với cấu trúc response tự luận của T10 (TV3), `diagnostics.py` được thiết kế độc lập. Ở bước tích hợp cuối (**T21A**), backend có thể gọi trực tiếp `run_cnf_pipeline_with_trace` để loại bỏ trùng lặp logic gom log trong `routes.py`.
4. **Kiểm tra cấu trúc thủ công ở từng wrapper riêng lẻ:** Khi gọi trực tiếp từng hàm biến đổi đơn lẻ trên `Grammar` dựng tay có ký hiệu chưa khai báo (không đi qua `parseGrammar`), chỉ `replaceTerminals`/`binarize` ném `ValueError`; hàm tổng `run_cnf_pipeline_with_trace` đã bổ sung `_check_cfg_preconditions` cho `start_symbol` và $V \cap \Sigma = \emptyset$ cùng nhánh bắt `ValueError` an toàn.

---

## 7. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. Cách thiết kế lớp adapter chuẩn hóa 5 kiểu log khác nhau (`EpsilonStepLog`, `UnitStepLog`, `UselessStepLog`, `TerminalStepLog`/`BinarizeStepLog`, `ValidateCNFResult`) thành một lược đồ JSON duy nhất `CNFStepDiagnostic` mà không phải sửa code của các thành viên khác.
2. Cách xây dựng bộ test snapshot / `copy.deepcopy` kiểm chứng bất biến đầu vào cho toàn bộ các hàm từ T04 đến T12, và phân biệt giữa "không sửa input" với "cô lập tham chiếu snapshot khi sửa output".
3. Vì sao cần `_check_cfg_preconditions` ở đầu `run_cnf_pipeline_with_trace` (dẫn chứng cụ thể ca $V \cap \Sigma \neq \emptyset$ mà nếu không chặn sớm sẽ bị `removeUnit` + `removeUseless` xóa sạch thành `is_cnf = True`).
4. Phân biệt xử lý lỗi của `convert_cfg_text_to_cnf_with_trace` (lỗi cú pháp từ `parseGrammar`), `run_cnf_pipeline_with_trace` (lỗi kiểu `TypeError` vs lỗi cấu trúc `errors`), và trường hợp bước `unchanged`.
5. Hạn chế về bộ nhớ snapshot $O(\text{steps} \times |P|_{\max})$ và lý do không gắn timestamp/thời gian vào JSON trace để bảo toàn tính xác định (*determinism*).

---

## 8. Minh chứng

- [ ] Ảnh chụp terminal chạy riêng bộ test T12 (`pytest tests/test_cnf_diagnostics.py -v` - **46 passed**): `evidence/T12/t12-task-tests-passed.png`.
- [ ] Ảnh chụp terminal chạy toàn dự án (`pytest -v` - **523 passed**): `evidence/T12/t12-all-tests-passed.png`.
- [ ] Ảnh xác nhận GitHub Actions (`CI / test` và `CI / docker-build`) xanh: `evidence/T12/t12-ci-green.png`.
- [ ] Link Pull Request nhánh `feature/T12-cnf-diagnostics` vào `develop`.

---

## 9. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
3. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 10/12/2026).
4. Python Software Foundation (2025). *Python 3.11 Documentation — `copy` & `dataclasses`*. https://docs.python.org/3.11/ (truy cập ngày 10/12/2026).
5. Tài liệu nội bộ của nhóm: `T04-remove-epsilon.md` (TV2), `T06-remove-unit.md` (TV3), `T07-remove-useless.md` (TV5), `T08-terminal-binarization.md` (TV3), `T09-cnf-validator.md` (TV2), `T11-cnf-rule-index.md` (TV1).

---

## 10. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ đối chiếu cấu trúc log của các module T04–T09, thiết kế lớp chuẩn hóa `CNFStepDiagnostic`/`CNFPipelineTrace`, viết khung code `diagnostics.py`, bộ test snapshot bất biến `test_cnf_diagnostics.py` và biên tập tài liệu Markdown.
- **Phần tự kiểm chứng:** Đã trực tiếp rà soát phạm vi thiết kế, xử lý lỗi biên $V \cap \Sigma \neq \emptyset$ phát hiện trong lúc chạy test, chạy thực tế `pytest` xác nhận **46/46 test T12** và **523/523 test toàn dự án** đều PASS, kiểm tra mẫu JSON thực tế và nắm vững mã nguồn để bảo vệ.
