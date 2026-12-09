# T08 - Thay Thế Terminal Và Nhị Phân Hóa (Replace Terminals & Binarization)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T08 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Nhóm công việc | Thuật toán cốt lõi (Core Algorithm - CNF Transformation) |
| Hàm chính | `replace_terminals` (`replaceTerminals`), `binarize_productions` (`binarize`) |
| Kiểu kết quả | `ReplaceTerminalsResult`, `BinarizeResult`, `TerminalStepLog`, `BinarizeStepLog` |
| Nhánh GitHub | `feature/T08-terminal-binarization` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Hạn hoàn thành | 01/12/2026 |
| Trạng thái | Hoàn thành (100%) |
| Đầu ra bàn giao | `replaceTerminals`, `binarize`, unit tests, ví dụ minh họa, file `.md` |

---

## 2. Mục tiêu

Sau khi văn phạm CFG đã trải qua các bước giản lược (T04: khử $\varepsilon$, T06: khử unit, T07: khử ký hiệu vô ích), các luật sinh vẫn có thể có dạng hỗn hợp terminal với biến (ví dụ $S \to aAb$) hoặc vế phải dài hơn 2 ký hiệu (ví dụ $S \to ABCD$).

Mục tiêu của T08 là hoàn tất 2 bước cuối để đưa văn phạm về **Dạng chuẩn Chomsky (CNF)**:
1. **`replaceTerminals`**: Thay thế mọi ký hiệu kết thúc (terminal) xuất hiện trong vế phải dài ($\ge 2$ ký hiệu) bằng các biến trung gian duy nhất $T_a \to a$, đồng thời tái sử dụng biến đã tạo nếu cùng terminal.
2. **`binarize`**: Tách mọi luật có độ dài vế phải $> 2$ thành chuỗi các luật nhị phân có đúng 2 biến ở vế phải ($A \to X_1 B_1$, $B_1 \to X_2 B_2$, ...).
3. Sinh tên biến trung gian duy nhất, tuyệt đối không trùng với các biến hoặc terminal đã có.
4. Giữ nguyên ngôn ngữ sinh ra ($L(G') = L(G)$), loại bỏ luật trùng lặp, bảo toàn tính bất biến đầu vào (immutability) và ghi log chi tiết trước/sau.

---

## 3. Cơ sở lý thuyết & Ví dụ minh họa

### 3.1. Định nghĩa Dạng chuẩn Chomsky (CNF)

Một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ ở dạng chuẩn Chomsky nếu mọi luật sinh trong $P$ đều thuộc một trong các dạng:
- $A \to BC$ với $A, B, C \in V$ (vế phải gồm đúng 2 biến)
- $A \to a$ với $A \in V, a \in \Sigma$ (vế phải gồm đúng 1 terminal)
- $S \to \varepsilon$ (chỉ cho phép ở ký hiệu bắt đầu $S$ nếu $\varepsilon \in L(G)$)

### 3.2. Ví dụ minh họa từng bước

Xét văn phạm sau bước giản lược:
```text
S -> a A b a
A -> a
```

**Bước 1 — `replaceTerminals`:**
- Trong luật `S -> a A b a` (độ dài $4 \ge 2$), có 2 terminal là `a` và `b`:
  - Tạo `T_A -> a` (dùng lại cho cả 2 vị trí chứa `a`).
  - Tạo `T_B -> b`.
- Luật `A -> a` có độ dài $1$ nên giữ nguyên.
- Kết quả sau bước 1:
  ```text
  S -> T_A A T_B T_A
  A -> a
  T_A -> a
  T_B -> b
  ```

**Bước 2 — `binarize`:**
- Luật `S -> T_A A T_B T_A` có độ dài $4 > 2$, tách thành chuỗi nhị phân bằng biến phụ `B1`, `B2`:
  ```text
  S -> T_A B1
  B1 -> A B2
  B2 -> T_B T_A
  A -> a
  T_A -> a
  T_B -> b
  ```
- Mọi luật lúc này đều đúng dạng $A \to BC$ hoặc $A \to a$, đạt chuẩn CNF hoàn chỉnh.

---

## 4. Thiết kế giải thuật & Độ phức tạp

Toàn bộ thuật toán được cài đặt tại [`app/algorithms/cnf/binarize.py`](../../../app/algorithms/cnf/binarize.py) và export tại [`app/algorithms/cnf/__init__.py`](../../../app/algorithms/cnf/__init__.py).

### 4.1. Đảm bảo tên biến trung gian duy nhất

- Khởi tạo tập `used_symbols = set(grammar.variables) | set(grammar.terminals)`.
- Với `replaceTerminals`: tạo tên gợi nhớ `T_<UPPER>` (hoặc `T_SYM` nếu là ký tự đặc biệt). Nếu tên đã nằm trong `used_symbols` (ví dụ `T_A` đã tồn tại từ trước), tự động tăng hậu tố `T_A_1`, `T_A_2`, ... cho đến khi duy nhất.
- Với `binarize`: dùng bộ đếm sinh `B1`, `B2`, ..., bỏ qua mọi tên đã có trong `used_symbols`.

### 4.2. Độ phức tạp thuật toán

Gọi $|P|$ là số luật sinh ban đầu và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải các luật sinh:
- **`replaceTerminals`**: Duyệt qua từng ký hiệu trong mọi vế phải, tra cứu/tạo biến trong `dict` và `set` mất $O(1)$ $\implies$ **Thời gian $O(L)$**, **Không gian $O(|P| + L)$**.
- **`binarize`**: Với mỗi luật độ dài $k > 2$, tách thành $k - 1$ luật nhị phân và tạo $k - 2$ biến mới $\implies$ **Thời gian $O(L)$**, **Không gian $O(L)$**.

---

## 5. Kịch bản kiểm thử & Kết quả

Bộ kiểm thử được đặt tại [`tests/test_cnf_binarize.py`](../../../tests/test_cnf_binarize.py) gồm 17 test cases:

| STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| 1 | `test_replace_terminals_mixed_and_reuse` | Thay terminal xen biến và tái sử dụng biến trung gian | PASSED |
| 2 | `test_replace_terminals_name_collision` | Tránh trùng khi `T_A` đã tồn tại sẵn trong văn phạm | PASSED |
| 3 | `test_replace_terminals_multichar_and_symbols` | Terminal nhiều ký tự (`id`) và ký tự đặc biệt (`+`) | PASSED |
| 4 | `test_binarize_long_production` | Binarize luật dài 4 biến thành chuỗi nhị phân chuẩn CNF | PASSED |
| 5 | `test_binarize_name_collision_with_existing_b1_b2` | Tránh trùng khi `B1`, `B2` đã tồn tại sẵn | PASSED |
| 6 | `test_already_cnf_grammar_unchanged` | Grammar đã đúng CNF giữ nguyên không tạo biến thừa | PASSED |
| 7 | `test_small_grammar_with_epsilon` | Grammar nhỏ `S -> a \| ε` giữ nguyên hoàn toàn | PASSED |
| 8 | `test_immutability_and_idempotence` | Bảo toàn grammar gốc và chạy lặp 2 lần không đổi | PASSED |
| 9 | `test_invalid_input_raises_type_error` | Ném `TypeError` với `None`, chuỗi, số, list (4 cases) | PASSED |
| 10 | `test_aliases_and_json_logs` | Kiểm tra alias và xuất log JSON đầy đủ | PASSED |
| 11 | `test_undeclared_rhs_symbol_raises_value_error` | Báo lỗi `ValueError` khi RHS chứa ký hiệu chưa khai báo | PASSED |
| 12 | `test_detailed_logs_and_json_serialization` | Kiểm tra `grammar_before`, `grammar_after`, `added/removed_rules`, `terminal_map`, JSON | PASSED |
| 13 | `test_empty_grammar_and_variables_without_productions` | Grammar rỗng `V={S, A}, P={}` không crash, không tự tạo biến/luật | PASSED |
| 14 | `test_multiple_long_rules_shared_terminals_and_unique_binarize_vars` | Nhiều luật dài cùng grammar tái sử dụng biến terminal và sinh `B_i` duy nhất | PASSED |
| 15 | `test_special_terminals_collision_t_sym` | Hai terminal đặc biệt `+`, `*` cùng base `T_SYM` sinh `T_SYM` và `T_SYM_1` | PASSED |
| 16 | `test_full_cnf_pipeline_integration` | Tích hợp toàn pipeline `parseGrammar -> T04 -> T06 -> T07 -> T08` (3 cases) | PASSED |

### Kết quả chạy Pytest thực tế

```powershell
.\.venv\Scripts\pytest.exe tests/test_cnf_binarize.py -v
```

```text
============================= 21 passed in 1.15s ==============================
```

Toàn bộ test suite dự án (`.\.venv\Scripts\pytest.exe -q`): **442 passed** (đã đồng bộ sau PR #15 bỏ key rỗng `productions={}` và PR #16 hoàn thiện T09 `validateCNF`).

### Minh chứng & Pull Request

- **PR #12 (`feature/T08-terminal-binarization` $\to$ `develop`):** Đã merge tại commit `c3a7853`.
- **PR #13 (`fix/T06-T08-sync` $\to$ `develop`):** Đã merge tại commit `4548098`.
- **Thư mục ảnh minh chứng:** `docs/contributions/TV3/evidence/T08/`

![T08 tests 21 passed](evidence/T08/01-t08-tests-21-passed.png)

![All tests 442 passed](evidence/T08/02-all-tests-442-passed.png)

![PR #12 and PR #13 merged](evidence/T08/03-pr12-pr13-merged.png)

![GitHub Actions passed](evidence/T08/04-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Tại sao phải chạy `replaceTerminals` trước `binarize` (hoặc ngược lại có được không)?**
   - Chạy `replaceTerminals` trước giúp mọi ký hiệu trong vế phải dài đều trở thành biến, sau đó `binarize` chỉ việc tách chuỗi thuần biến thành các cặp 2 biến. Nếu làm ngược lại cũng ra kết quả tương đương, nhưng làm `replaceTerminals` trước giúp cấu trúc log trực quan hơn khi hiển thị cho người học.
2. **Tại sao phải tái sử dụng biến trung gian `T_a`?**
   - Nếu mỗi lần gặp terminal `a` lại tạo một biến mới (`T_a1 -> a`, `T_a2 -> a`, ...), số lượng biến và số luật sinh sau CNF sẽ phình to không cần thiết, làm chậm bước quy hoạch động CYK ($O(n^3 \cdot |P|)$).
3. **Cách đảm bảo không bao giờ trùng tên biến trung gian?**
   - Khởi tạo tập `used_symbols` từ hợp của `grammar.variables` và `grammar.terminals`, sau đó mọi biến mới sinh ra đều được kiểm tra tránh tập này và cập nhật ngay vào `used_symbols`.
