# T17 - Mô Hình Dữ Liệu Giải Thích CYK & Thống Kê Độ Phức Tạp

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T17 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Hạng mục | Thuật toán / API Contract |
| Hàm & Lớp chính | `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity`, `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason` |
| Nhánh GitHub | `feature/T17-cyk-explanation` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Bàn giao cho | TV4 sử dụng trực tiếp ở **T19** (render giao diện giải thích & thống kê) |
| Phạm vi | Chỉ xây dựng explanation model, complexity stats và API contract JSON; **không render parse tree hoặc panel UI** |

---

## 2. Mục tiêu

1. Xây dựng mô hình dữ liệu giải thích CYK (`CYKExplanation`) từ ô đích $T[0, n]$, bảng quy hoạch động (`CYKTable`), tập backpointer (`CYKTraceEntry`) và các lỗi đầu vào (nếu có).
2. Với kết quả **Accepted**: trích xuất luật sinh và điểm chia chính (`primary_splits`: `split`, hai ô con trái/phải, chuỗi con tương ứng), số cách sinh tại ô đích và phát hiện **grammar mơ hồ (`is_ambiguous`)**.
3. Với kết quả **Rejected**: phân loại chính xác nguyên nhân không thể sinh tiếp (`EMPTY_STRING_NOT_ACCEPTED`, `UNKNOWN_TERMINAL`, `NO_TERMINAL_PRODUCER`, `EMPTY_BASE_CELL`, `NO_VALID_COMBINATION`, `START_SYMBOL_MISSING`, `INPUT_ERROR`).
4. Trả về đầy đủ thống kê độ phức tạp (`n`, `production_count`, `table_cells`, `non_empty_cells`, `split_evaluations`, `combination_checks`, `trace_entries_count`, `estimated_operations`, `theoretical_time`, `theoretical_space`) qua module contract và `POST /api/cyk`.

---

## 3. Thiết kế Module & API Contract (Bàn giao cho TV4 — T19)

### 3.1. Các file mã nguồn liên quan

- [`app/algorithms/cyk/explanation.py`](../../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- [`app/algorithms/cyk/__init__.py`](../../../app/algorithms/cyk/__init__.py): Export toàn bộ hàm & dataclass của T17.
- [`app/routes.py`](../../../app/routes.py): Nối `run_cyk` (T14) + `explain_cyk` (T17) vào `POST /api/cyk`, trả thêm các trường `cyk`, `explanation`, `complexity`, `accepted`, `membership`.
- [`tests/test_cyk_explanation.py`](../../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.

### 3.2. Cấu trúc JSON trả về từ `POST /api/cyk` (Contract cho T19)

Khi hợp lệ (HTTP `200`):
```json
{
  "success": true,
  "cyk_implemented": true,
  "accepted": true,
  "membership": "Accepted",
  "cyk": { "...": "CYKResult.to_dict() từ T14" },
  "explanation": {
    "accepted": true,
    "membership": "Accepted",
    "start_symbol": "S",
    "tokens": ["b", "a", "a", "b", "a"],
    "top_cell_variables": ["A", "C", "S"],
    "is_ambiguous": true,
    "root_derivation_count": 2,
    "total_derivation_count": 2,
    "summary": "Chuỗi độ dài n = 5 được CHẤP NHẬN (Accepted)...",
    "primary_splits": [
      {
        "variable": "S",
        "rule": "S -> A B",
        "rule_rhs": ["A", "B"],
        "source": "binary",
        "start": 0,
        "length": 5,
        "split": 3,
        "left_cell": [0, 3],
        "right_cell": [3, 2],
        "left_variable": "A",
        "right_variable": "B",
        "left_substring": ["b", "a", "a"],
        "right_substring": ["b", "a"]
      }
    ],
    "rejection_reasons": [],
    "input_errors": [],
    "complexity": {
      "n": 5,
      "variable_count": 4,
      "terminal_count": 2,
      "production_count": 8,
      "table_cells": 15,
      "non_empty_cells": 14,
      "split_evaluations": 20,
      "combination_checks": 36,
      "trace_entries_count": 28,
      "estimated_operations": 1000,
      "theoretical_time": "O(n^3 * |P|)",
      "theoretical_space": "O(n^2 * |V|)"
    }
  },
  "complexity": { "...": "trùng với explanation.complexity" }
}
```

Khi có lỗi đầu vào (HTTP `400`):
- Trả `success: false`, `errors: [...]`, kèm `explanation` có `rejection_reasons[0].code == "INPUT_ERROR"` để T19 luôn xử lý thống nhất theo một schema duy nhất.

### 3.3. Bảng mã nguyên nhân Rejected (`CYKRejectionReason.code`)

| Mã lỗi (`code`) | Ý nghĩa |
|---|---|
| `INPUT_ERROR` | Văn phạm CFG có lỗi cú pháp hoặc chuỗi đầu vào rỗng không hợp lệ |
| `EMPTY_STRING_NOT_ACCEPTED` | Chuỗi đầu vào là `ε` ($n = 0$) nhưng văn phạm không có luật $S \to \varepsilon$ |
| `UNKNOWN_TERMINAL` | Chuỗi chứa token không thuộc bảng chữ cái $\Sigma$ của văn phạm |
| `NO_TERMINAL_PRODUCER` | Token thuộc $\Sigma$ nhưng không có luật sinh dạng $A \to a$ trong CNF |
| `EMPTY_BASE_CELL` | Hàng cơ sở (độ dài 1) có ít nhất một ô $T[i, 1] = \emptyset$ |
| `NO_VALID_COMBINATION` | Hàng cơ sở đầy đủ nhưng ô đích $T[0, n] = \emptyset$ do không có điểm chia $(B, C)$ khớp luật nhị phân |
| `START_SYMBOL_MISSING` | Ô đích $T[0, n]$ khác rỗng nhưng không chứa ký hiệu bắt đầu $S$ |

---

## 4. Công thức thống kê độ phức tạp

Với chuỗi đầu vào độ dài $n$ và văn phạm CNF $G = (V, \Sigma, P, S)$:
- **Số ô bảng tam giác (`table_cells`):** $\frac{n(n + 1)}{2}$ (bằng $0$ khi $n = 0$).
- **Tổng số điểm chia (`split_evaluations`):** $\sum_{\ell=2}^{n} (n - \ell + 1)(\ell - 1) = \frac{n(n^2 - 1)}{6}$.
- **Số phép kết hợp thực tế (`combination_checks`):**
  $$\sum_{\ell=2}^{n} \sum_{i=0}^{n-\ell} \sum_{k=1}^{\ell-1} |T[i, k]| \cdot |T[i+k, \ell-k]|$$
- **Ước lượng độ phức tạp lý thuyết:** Thời gian $O(n^3 \cdot |P|)$ (`estimated_operations` $= n^3 \cdot |P|$, bằng $0$ khi $n = 0$), bộ nhớ $O(n^2 \cdot |V|)$.

---

## 5. Kết quả kiểm thử tự động

Bộ kiểm thử được đặt tại [`tests/test_cyk_explanation.py`](../../../tests/test_cyk_explanation.py):

| STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| 1 | `test_explain_cyk_short_string_accepted_and_rejected` | Chuỗi ngắn $n=1$ (Accepted & Rejected thiếu start symbol) | PASSED |
| 2 | `test_explain_cyk_empty_string_accepted_and_rejected` | Chuỗi rỗng `ε` ($n=0$) có và không có $S \to \varepsilon$ | PASSED |
| 3 | `test_explain_cyk_classic_accepted_key_splits_and_complexity` | Chuỗi `baaba` ($n=5$): kiểm tra `primary_splits` và `complexity` | PASSED |
| 4 | `test_explain_cyk_long_string_complexity_formulas` | Chuỗi dài $n=12$: kiểm chứng công thức số ô, split, phép kết hợp | PASSED |
| 5 | `test_explain_cyk_ambiguous_grammar_detection` | Grammar mơ hồ `S -> S S \| a` với `aaa`: `is_ambiguous=True`, `total_derivation_count=2` | PASSED |
| 6 | `test_explain_cyk_ambiguity_only_in_child_subtree` | Mơ hồ chỉ nằm ở nhánh con (`root_derivation_count=1`, `total_derivation_count=2`) | PASSED |
| 7 | `test_explain_cyk_unknown_terminal_and_no_producer` | Terminal lạ ngoài $\Sigma$ và token không có luật sinh | PASSED |
| 8 | `test_explain_cyk_rejected_no_valid_combination` | Hàng cơ sở đầy đủ nhưng ô đích rỗng (`NO_VALID_COMBINATION`) | PASSED |
| 9 | `test_explain_cyk_input_error_model_and_type_validation` | `explain_cyk_input_error`, JSON serialization và `TypeError` | PASSED |
| 10 | `test_api_cyk_contract_accepted_rejected_ambiguous_and_errors` | API contract `POST /api/cyk` cho Accepted, Rejected, Ambiguous, Error, non-JSON, 413 | PASSED |

Kết quả chạy thực tế:
```powershell
.\.venv\Scripts\pytest.exe tests/test_cyk_explanation.py -v
# 10 passed

.\.venv\Scripts\pytest.exe -q
# 691 passed (trước bổ sung test nhánh con: 690 passed in 2.29s như ảnh minh chứng)
```

### Ảnh minh chứng kiểm thử
- Thư mục ảnh minh chứng: `docs/contributions/TV3/evidence/T17/`

![T17 tests 9 passed](evidence/T17/01-t17-tests-9-passed.png)

![All tests 690 passed](evidence/T17/02-all-tests-690-passed.png)

![PR #33 merged](evidence/T17/03-pr33-merged.png)

![GitHub Actions CI passed](evidence/T17/04-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Làm sao phân biệt chính xác giữa các nguyên nhân Rejected trong CYK?**
   - Kiểm tra lần lượt từ nguyên nhân sớm nhất: lỗi đầu vào (`INPUT_ERROR`) $\to$ chuỗi rỗng ($n=0$) $\to$ token ngoài $\Sigma$ (`UNKNOWN_TERMINAL`) / không có luật sinh terminal (`NO_TERMINAL_PRODUCER`) $\to$ ô hàng cơ sở rỗng (`EMPTY_BASE_CELL`) $\to$ ô đích rỗng do không ghép được cặp nhị phân (`NO_VALID_COMBINATION`, kèm độ dài lớn nhất còn sinh được biến) $\to$ ô đích khác rỗng nhưng thiếu $S$ (`START_SYMBOL_MISSING`).
2. **Tại sao `combination_checks` thực tế thường nhỏ hơn $n^3 \cdot |P|$?**
   - $O(n^3 \cdot |P|)$ là cận trên lý thuyết trong trường hợp xấu nhất khi mọi ô đều chứa nhiều biến. Thực tế với bảng DP thưa và chỉ mục luật `CNFRuleIndex` (T11), số phép ghép cặp thực tế `|T[i, k]| * |T[i+k, l-k]|` nhỏ hơn nhiều, giúp phản ánh chính xác hiệu năng thực thi.
3. **Cách phát hiện grammar mơ hồ (`is_ambiguous`) mà không cần dựng toàn bộ cây phân tích cú pháp?**
   - Duyệt BFS theo đồ thị backpointer bắt đầu từ `(0, n, S)`: nếu có bất kỳ nút `(start, length, variable)` nào nằm trên nhánh dẫn xuất hợp lệ có nhiều hơn 1 `CYKTraceEntry` (`len(entries) > 1`), văn phạm chắc chắn có ít nhất 2 cây dẫn xuất khác nhau cho chuỗi đang xét.
