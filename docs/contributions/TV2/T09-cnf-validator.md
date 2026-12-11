# T09 - CNF Validator và Diagnostics (`validateCNF`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T09 |
| Người thực hiện | Phạm Đăng Khôi - TV2 |
| Nhóm công việc | Thuật toán cốt lõi (CFG -> CNF) |
| Hàm / lớp chính | `validate_cnf` (`validateCNF`), `CNFViolationCode`, `CNFViolation`, `CNFRuleCheck`, `ValidateCNFResult` |
| Nhánh GitHub | `feature/T09-cnf-validator` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | **R09** (TV2 viết chính), góp phần vào **R10** (tổng hợp pipeline CFG -> CNF) |
| Đầu ra bàn giao | `app/algorithms/cnf/validate_cnf.py`, re-export `__init__.py`, `tests/test_validate_cnf.py`, bảng điều kiện CNF và file `.md` |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Xây dựng bộ kiểm chứng tự động `validateCNF(grammar)` xác nhận một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ có đạt **Dạng chuẩn Chomsky (CNF)** hay không trước khi đưa vào bước lập chỉ mục luật (T11) và thuật toán CYK (T13/T14).
- Kiểm tra chi tiết **từng luật sinh** và báo lỗi theo cấu trúc rõ ràng: mã vi phạm (`code`), luật vi phạm (`rule`), lý do (`message`), gợi ý khắc phục (`suggestion`) và bước pipeline cần chạy (`fix_step`).
- Đảm bảo không sửa đổi `Grammar` đầu vào, kết quả chạy lặp luôn giống nhau (deterministic) và chuyển đổi trực tiếp sang JSON (`to_dict()`).

### 2.2. Phạm vi

- **Trong phạm vi T09:** Cài đặt `app/algorithms/cnf/validate_cnf.py`, export trong `app/algorithms/cnf/__init__.py`, viết 53 test case trong `tests/test_validate_cnf.py` (kèm test tích hợp pipeline T04 -> T08) và tài liệu `T09-cnf-validator.md`. *(Bản gốc PR #14 gồm 46 test; bổ sung thêm 7 test ở `fix/T09-validator-strict` theo review của nhóm trưởng.)*
- **Ngoài phạm vi T09:** Không sửa mã nguồn thuật toán của các task khác (T02–T08); không dựng chỉ mục CNF (T11) và chưa ghép bộ log tổng hợp toàn pipeline (T12).

---

## 3. Cơ sở lý thuyết và Bảng điều kiện CNF

Một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ ở **Dạng chuẩn Chomsky (CNF)** khi mọi luật sinh $A \to \alpha \in P$ đều thỏa một trong ba dạng chuẩn sau:

| Dạng luật | Ký hiệu | Điều kiện hợp lệ | Nhãn `form` trong `CNFRuleCheck` | Ví dụ hợp lệ |
|---|---|---|---|---|
| Luật nhị phân | $A \to BC$ | $A, B, C \in V$, độ dài vế phải bằng 2 | `"A -> BC"` | `S -> A B`, `B1 -> T_ID T_NUM` |
| Luật sinh terminal | $A \to a$ | $A \in V$, $a \in \Sigma$, độ dài vế phải bằng 1 | `"A -> a"` | `A -> a`, `T_ID -> id` |
| Ngoại lệ chuỗi rỗng | $S \to \varepsilon$ | $A = S$ (start symbol), $\alpha = \varepsilon$ (`()`), và **$S$ không xuất hiện ở vế phải** của bất kỳ luật nào | `"S -> ε"` | `S0 -> ε` (khi `S0` không ở vế phải) |

### Quy ước thiết kế cho 2 trường hợp biên

1. **Ký hiệu bắt đầu $S$ xuất hiện ở vế phải (chuẩn Hopcroft vs Sipser):**
   - Trong tài liệu của Hopcroft, Motwani & Ullman [2], luật $S \to SA$ **vẫn hợp lệ** nếu văn phạm **không có** $S \to \varepsilon$. Chỉ khi tồn tại đồng thời $S \to \varepsilon$ và $S$ nằm ở vế phải thì mới có nguy cơ sinh $\varepsilon$ ở giữa dẫn xuất, nên validator báo lỗi `START_ON_RHS_WITH_EPSILON`.
   - Khác biệt với chuẩn Sipser chặt [1] (cấm $S$ ở vế phải trong mọi trường hợp): pipeline của nhóm áp dụng thống nhất chuẩn **Hopcroft** ở cả `removeEpsilon` (T04) lẫn `validateCNF` (T09) — chỉ sinh `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, nên vừa giữ văn phạm CNF gọn nhất vừa đảm bảo $\varepsilon \in L(G)$ an toàn cho CYK.
2. **Văn phạm rỗng / ngôn ngữ rỗng ($P = \emptyset$):**
   - Ví dụ `Grammar()` hoặc kết quả `removeUseless` của văn phạm chu trình `S -> A, A -> B, B -> A` (`V = {S}, P = {}`).
   - Validator trả `is_cnf = True` (vì không có luật nào vi phạm dạng CNF) kèm cảnh báo rõ trong `warnings` để bước CYK phía sau vẫn xử lý an toàn và kết luận *Rejected*.

---

## 4. Bảng mã vi phạm (`CNFViolationCode`)

| STT | Mã vi phạm | Cấp kiểm tra | Điều kiện phát hiện | `fix_step` gợi ý | Gợi ý khắc phục |
|---:|---|---|---|---|---|
| 1 | `INVALID_LHS` | Theo luật | `lhs ∉ V` | `parseGrammar` | Vế trái phải là biến hợp lệ trong tập `V` |
| 2 | `UNDECLARED_SYMBOL` | Theo luật | Có ký hiệu `s` trong `rhs` với `s ∉ V ∪ Σ` | `parseGrammar` | Khai báo đủ biến và terminal trước khi kiểm chứng |
| 3 | `INVALID_START_SYMBOL` | Cấp grammar (`rhs=None`) | `start_symbol` rỗng/sai kiểu, hoặc `(|P| > 0` hay `V ≠ ∅)` mà `S ∉ V` | `parseGrammar` | Kiểm tra lại `start_symbol` hoặc khai báo luật cho `S` |
| 4 | `OVERLAPPING_SYMBOL_SETS` | Cấp grammar (`rhs=None`) | Tập biến và tập terminal giao nhau (`V ∩ Σ ≠ ∅`) | `parseGrammar` | Tách biệt hoàn toàn tên biến và tên terminal ($V \cap \Sigma = \emptyset$) |
| 5 | `EPSILON_NOT_START` | Theo luật | `rhs == ()` và `lhs != S` | `removeEpsilon` | Khử luật sinh $\varepsilon$ ở các biến khác `S` |
| 6 | `START_ON_RHS_WITH_EPSILON` | Theo luật | `lhs == S`, `rhs == ()` và `S` nằm ở vế phải luật khác (hoặc chính nó) | `addFreshStart` | Tạo ký hiệu bắt đầu mới (`S0`) không xuất hiện ở vế phải |
| 7 | `UNIT_PRODUCTION` | Theo luật | `len(rhs) == 1` và `rhs[0] ∈ V` | `removeUnit` | Khử luật đơn vị `A -> B` bằng unit-closure |
| 8 | `TERMINAL_IN_BINARY` | Theo luật | `len(rhs) == 2` và có terminal (`aB`, `Ab`, `ab`) | `replaceTerminals` | Thay terminal bằng biến trung gian `T -> a` |
| 9 | `LONG_RHS` | Theo luật | `len(rhs) >= 3` *(kiểm tra độc lập ngay cả khi có `UNDECLARED_SYMBOL`)* | `binarize` *(hoặc `replaceTerminals` nếu còn terminal)* | Nếu còn terminal thì chạy `replaceTerminals` trước, rồi chạy `binarize` |

Ngoài 9 lỗi trên, `warnings` ghi nhận 2 tình huống không làm `is_cnf = False`:
- Văn phạm không có luật sinh nào (`total_rules == 0`).
- Có biến thuộc `V` nhưng chưa có luật sinh (gợi ý chạy `removeUseless`).

---

## 5. Thiết kế giải thuật và Độ phức tạp

### 5.1. Cấu trúc dữ liệu trả về

Cài đặt tại [validate_cnf.py](../../../app/algorithms/cnf/validate_cnf.py), re-export qua [`__init__.py`](../../../app/algorithms/cnf/__init__.py):

- `CNFViolationCode(StrEnum)`: 9 mã vi phạm dạng chuỗi, tương thích Python 3.11+.
- `CNFViolation`: `code`, `lhs`, `rhs` (`Production | None`), `message`, `suggestion`, `fix_step`, `to_dict()`.
- `CNFRuleCheck`: `lhs`, `rhs`, `form`, `codes`, property `is_valid`, `to_dict()`.
- `ValidateCNFResult`: `is_cnf`, `violations`, `rule_checks`, `warnings`, `summary`, `to_dict()` (kèm `"step": "validate_cnf"` để tích hợp T12).
- Bất biến của `summary`:
  - `valid_rules == binary_rules + terminal_rules + start_epsilon_rules`
  - `valid_rules + invalid_rules == total_rules`
  - `violation_count == len(violations)` (có thể lớn hơn `invalid_rules` nếu 1 luật có 2 lỗi hoặc có lỗi cấp grammar `INVALID_START_SYMBOL`).

### 5.2. Pseudocode

```text
function validate_cnf(G):
    if G is not Grammar:
        raise TypeError

    S <- G.start_symbol
    known <- G.variables ∪ G.terminals
    has_start_eps <- (S is str) and (ε in G.get_productions(S))
    rules_with_start <- all rules (A -> alpha) sorted where S in alpha if has_start_eps else []
    violations <- [], rule_checks <- [], warnings <- []

    if S not str or S.strip() == "" or ((|P| > 0 or V != ∅) and S not in G.variables):
        add INVALID_START_SYMBOL(lhs=S, rhs=None) to violations

    if G.variables ∩ G.terminals != ∅:
        add OVERLAPPING_SYMBOL_SETS(rhs=None) to violations

    for each lhs in sorted(G.productions.keys()):
        for each rhs in sorted(G.productions[lhs]):
            codes <- []
            form <- "invalid"

            if lhs not in G.variables:
                append INVALID_LHS to codes and violations

            undeclared <- unique symbols in rhs not in known
            if undeclared is not empty:
                append UNDECLARED_SYMBOL to codes and violations

            if len(rhs) >= 3:
                append LONG_RHS (fix_step = "replaceTerminals" if any terminal in rhs else "binarize")
            else if undeclared is empty:
                if len(rhs) == 0:
                    if lhs != S:
                        append EPSILON_NOT_START
                    else if rules_with_start is not empty:
                        append START_ON_RHS_WITH_EPSILON
                    else:
                        form <- "S -> ε"
                else if len(rhs) == 1:
                    if rhs[0] in G.terminals:
                        form <- "A -> a"
                    else:
                        append UNIT_PRODUCTION
                else if len(rhs) == 2:
                    if rhs[0] in G.variables and rhs[1] in G.variables:
                        form <- "A -> BC"
                    else:
                        append TERMINAL_IN_BINARY

            if codes is not empty:
                form <- "invalid"
                invalid_rules += 1
            else:
                increment counter matching form

            append CNFRuleCheck(lhs, rhs, form, codes) to rule_checks

    collect warnings (empty grammar, variables without rules)
    return ValidateCNFResult(is_cnf=(len(violations) == 0), ...)
```

### 5.3. Độ phức tạp

Gọi $|P|$ là số luật sinh và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải:
- **Kiểm tra từng luật & tìm `rules_with_start`:** mỗi ký hiệu ở vế phải được duyệt hằng số lần, tra cứu tập hợp `set` trung bình $O(1)$ $\implies$ **$O(L)$**.
- **Sắp xếp để kết quả xác định (`sorted`):** **$O(|P| \log |P|)$** (nhờ vậy output JSON luôn giống nhau giữa các lần chạy).
- **Tổng thời gian:** **$O(|P| \log |P| + L)$**.
- **Không gian phụ:** **$O(|P| + L)$** để lưu `rule_checks`, `violations` và chuỗi định dạng luật.

---

## 6. Ví dụ Input / Output JSON thực tế

Với văn phạm đầu vào:

```text
S -> a S b | A | ε
A -> B | ε
B -> b
```

Output thực tế của `validateCNF(grammar).to_dict()`:

```json
{
  "step": "validate_cnf",
  "is_cnf": false,
  "summary": {
    "total_rules": 6,
    "valid_rules": 1,
    "binary_rules": 0,
    "terminal_rules": 1,
    "start_epsilon_rules": 0,
    "invalid_rules": 5,
    "violation_count": 5
  },
  "violations": [
    {
      "code": "EPSILON_NOT_START",
      "lhs": "A",
      "rhs": [],
      "rule": "A -> ε",
      "message": "Luật A -> ε không hợp lệ vì 'A' không phải ký hiệu bắt đầu 'S'.",
      "suggestion": "Chạy bước removeEpsilon để khử các luật sinh ε ở biến khác start.",
      "fix_step": "removeEpsilon"
    },
    {
      "code": "UNIT_PRODUCTION",
      "lhs": "A",
      "rhs": ["B"],
      "rule": "A -> B",
      "message": "Luật A -> B là luật đơn vị (vế phải chỉ gồm 1 biến).",
      "suggestion": "Chạy bước removeUnit để thay thế luật đơn vị bằng unit-closure.",
      "fix_step": "removeUnit"
    },
    {
      "code": "START_ON_RHS_WITH_EPSILON",
      "lhs": "S",
      "rhs": [],
      "rule": "S -> ε",
      "message": "Văn phạm có S -> ε nhưng 'S' vẫn xuất hiện ở vế phải: S -> a S b.",
      "suggestion": "Chạy addFreshStart (hoặc removeEpsilon) để tạo ký hiệu bắt đầu mới không xuất hiện ở vế phải.",
      "fix_step": "addFreshStart"
    },
    {
      "code": "UNIT_PRODUCTION",
      "lhs": "S",
      "rhs": ["A"],
      "rule": "S -> A",
      "message": "Luật S -> A là luật đơn vị (vế phải chỉ gồm 1 biến).",
      "suggestion": "Chạy bước removeUnit để thay thế luật đơn vị bằng unit-closure.",
      "fix_step": "removeUnit"
    },
    {
      "code": "LONG_RHS",
      "lhs": "S",
      "rhs": ["a", "S", "b"],
      "rule": "S -> a S b",
      "message": "Vế phải có độ dài 3 (> 2) và vẫn còn terminal.",
      "suggestion": "Chạy replaceTerminals để thay terminal bằng biến trung gian, sau đó chạy binarize để tách về độ dài 2.",
      "fix_step": "replaceTerminals"
    }
  ],
  "rule_checks": [
    {"lhs": "A", "rhs": [], "rule": "A -> ε", "form": "invalid", "is_valid": false, "codes": ["EPSILON_NOT_START"]},
    {"lhs": "A", "rhs": ["B"], "rule": "A -> B", "form": "invalid", "is_valid": false, "codes": ["UNIT_PRODUCTION"]},
    {"lhs": "B", "rhs": ["b"], "rule": "B -> b", "form": "A -> a", "is_valid": true, "codes": []},
    {"lhs": "S", "rhs": [], "rule": "S -> ε", "form": "invalid", "is_valid": false, "codes": ["START_ON_RHS_WITH_EPSILON"]},
    {"lhs": "S", "rhs": ["A"], "rule": "S -> A", "form": "invalid", "is_valid": false, "codes": ["UNIT_PRODUCTION"]},
    {"lhs": "S", "rhs": ["a", "S", "b"], "rule": "S -> a S b", "form": "invalid", "is_valid": false, "codes": ["LONG_RHS"]}
  ],
  "warnings": []
}
```

---

## 7. Kiểm thử và kết quả thực tế

### 7.1. Môi trường thực thi

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`

### 7.2. Lệnh chạy

```powershell
# Chạy riêng bộ test T09
.venv\Scripts\python.exe -m pytest tests/test_validate_cnf.py -v

# Chạy toàn bộ bộ test dự án
.venv\Scripts\python.exe -m pytest -v
```

### 7.3. Bảng tổng hợp kết quả toàn dự án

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
| `tests/test_tokenizer_cnf_sync.py` | Fix đồng bộ (PR #15, TV2) | 36 | 36 | 0 | — |
| **`tests/test_validate_cnf.py`** | **T09 (TV2)** | **53** | **53** | **0** | **0.41s** |
| **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T09 + PR #15** | **442** | **442** | **0** | **0.71s** |

> *Ghi chú:* Thời gian chạy trong bảng chỉ mang tính tham khảo. Thời gian chạy phụ thuộc cấu hình máy và môi trường Python. *(Mốc lịch sử: khi merge PR #14 của T09 là **399/399** với 46 test T09; sau khi merge PR #15 `fix/tokenizer-cnf-consistency` là **435/435**; sau bản siết chặt review `fix/T09-validator-strict` là **442/442** với 53 test T09.)*

*(Lỗi nhỏ phát hiện trong lần chạy đầu: `test_deterministic_output` dùng biến `C` ở vế phải nhưng quên khai báo dòng `C -> c`, khiến `parseGrammar` báo `UNDEFINED_VARIABLE`. Sau khi thêm `C -> c`, cả 46/46 test T09 và 399/399 test toàn dự án đều PASS.)*

### 7.4. Ma trận kiểm thử T09 (`tests/test_validate_cnf.py` - 53 test)

| Nhóm kiểm thử | Số test | Kịch bản chính | Expected | Actual | Trạng thái |
|---|---:|---|---|---|---|
| `TestValidCNF` | 9 | CNF chuẩn `A->BC`/`A->a`; `S0->ε` không ở RHS; chỉ có `S0->ε`; terminal `id`/`num` + biến `T_ID`/`B1`; `S->SA\|a` (Hopcroft); `Grammar()` rỗng; `V={S}, P={}` và `P={"S": set()}`; biến thừa không có luật | `is_cnf=True`, `violations=[]`, có `warnings` đúng trường hợp rỗng / biến trống | 9/9 khớp | **PASS** |
| `TestCNFViolations` | 24 | Đủ 9 mã lỗi (gồm `OVERLAPPING_SYMBOL_SETS` cho $V \cap \Sigma \neq \emptyset$); `START_ON_RHS_WITH_EPSILON` (1 luật & rút gọn > 3 luật); `UNIT_PRODUCTION` (`S->A`, `S->S`); `TERMINAL_IN_BINARY` (`aB`, `Ab`, `ab`, `id num`); `LONG_RHS` thuần biến vs có terminal; `UNDECLARED_SYMBOL` (lọc trùng, tách độc lập `LONG_RHS` trên `S->AZa`, không đoán `UNIT_PRODUCTION` trên `S->Z`); `INVALID_LHS` + `LONG_RHS`; `INVALID_START_SYMBOL` kể cả khi `P={}` (`""`, `"   "`, `S∉V`, `None`); tối ưu bỏ qua quét `rules_with_start` khi không có `S->ε` | `is_cnf=False`, đúng mã `CNFViolationCode`, đúng `fix_step`, `summary` nhất quán | 24/24 khớp | **PASS** |
| `TestMultipleViolations` | 2 | Văn phạm có 5 lỗi khác nhau cùng lúc; kiểm tra bất biến `summary` | Trả đủ 5 lỗi theo thứ tự sorted, `valid_rules + invalid_rules == total_rules` | 2/2 khớp | **PASS** |
| `TestValidateCNFContract` | 9 | Input sai kiểu (`None`, `str`, `int`, `dict`, `list`); bất biến `deepcopy`; chạy lặp 3 lần determinism; `json.dumps` (gồm `rhs=None`); alias `validateCNF is validate_cnf` | `TypeError` với input sai; không mutate; JSON hợp lệ | 9/9 khớp | **PASS** |
| `TestCNFPipelineValidation` | 9 | 7 grammar chạy trọn pipeline T04->T08 rồi `validateCNF`; kiểm tra **từng bước** lỗi biến mất đúng thứ tự trên `S->ASA\|aB, A->B\|S, B->b\|ε`; chu trình ngôn ngữ rỗng `S->A->B->A` | Sau mỗi bước hết đúng mã lỗi tương ứng; cuối pipeline `is_cnf=True` | 9/9 khớp | **PASS** |

---

## 8. Hạn chế và lưu ý tích hợp

1. **Chỉ kiểm tra cú pháp dạng chuẩn CNF:** `validateCNF` kiểm tra từng luật có thuộc `A -> BC`, `A -> a`, `S -> ε` hay không; nó **không** chứng minh văn phạm sau biến đổi sinh cùng ngôn ngữ với văn phạm gốc ($L(G') = L(G)$). Việc đối chiếu ngôn ngữ thuộc bộ test tích hợp (T05, T15, T16).
2. **Khác biệt Hopcroft vs Sipser:** Hiện chấp nhận $S$ ở vế phải khi không có $S \to \varepsilon$. Nếu cần chuyển sang chuẩn Sipser chặt, chỉ cần bổ sung điều kiện kiểm tra `start in rhs` cho mọi luật nhị phân.
3. **Lưu ý khi rà soát T06 & T08 (phục vụ T12 / T23):**
   - Trong `binarize.py` (T08), tên biến trung gian `T_A`, `T_SYM_1` có dấu gạch dưới `_` *(đã merge vào `develop` qua **PR #15** `fix/tokenizer-cnf-consistency`: mở rộng regex `VARIABLE` trong `tokenizer.py` thành `[A-Z][0-9]*(?:_[A-Z0-9]+)*'*`, giúp round-trip CNF dạng text qua `parseGrammar` thành công).*
   - `binarize.py` chưa chia sẻ hậu tố chung giữa các luật dài nên số biến `B_i` có thể tăng đáng kể (cần theo dõi trong thực nghiệm T23).
   - Trong `remove_unit.py` (T06), dòng log Bước 4 dùng `"".join(rhs)` nên terminal nhiều ký tự như `("id", "num")` hiển thị dính thành `"idnum"` (chỉ ảnh hưởng chuỗi log).
4. **Hợp đồng cho các task kế tiếp:**
   - **T11 (`buildCNFIndex`):** có thể gọi `res = validateCNF(grammar)` ở đầu hàm; nếu `not res.is_cnf` thì ném `ValueError` kèm danh sách `res.violations`.
   - **T12 (`cnf_diagnostics`):** dùng trực tiếp `validateCNF(grammar).to_dict()` (đã có khóa `"step": "validate_cnf"` và `"summary"`).
   - **T15 (`test_cnf`):** thay thế helper kiểm tra CNF cục bộ bằng `validateCNF` chính thức.

---

## 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. Ba điều kiện của Dạng chuẩn Chomsky và lý do cần điều kiện phụ "$S$ không xuất hiện ở vế phải khi có $S \to \varepsilon$".
2. So sánh chuẩn Hopcroft (đang cài thống nhất ở T04 và T09) với chuẩn Sipser chặt; giải thích vì sao chỉ cần tạo `S0` khi $S \in \text{nullable}$ và $S$ xuất hiện ở vế phải.
3. Lý do coi văn phạm rỗng / ngôn ngữ rỗng ($P = \emptyset$) là `is_cnf = True` kèm `warnings` thay vì báo lỗi.
4. Giải thích cách `validateCNF` phân biệt `fix_step` cho luật dài `len(rhs) >= 3` (`replaceTerminals` khi còn terminal vs `binarize` khi thuần biến).
5. Cách xử lý khi một luật có nhiều lỗi đồng thời (ví dụ `INVALID_LHS` + `LONG_RHS`) và lý do `violation_count` có thể lớn hơn `invalid_rules`.
6. Phân tích độ phức tạp $O(|P| \log |P| + L)$ và lý do phải sắp xếp `sorted` trước khi duyệt.

---

## 10. Minh chứng

- [x] Ảnh chụp terminal chạy riêng bộ test T09 (`pytest tests/test_validate_cnf.py -v` - **46 passed**):

  ![T09 task tests passed](evidence/T09/t09-task-tests-passed.png)

- [x] Ảnh chụp terminal chạy toàn dự án (`pytest -v` - **399 passed**):

  ![T09 all tests passed](evidence/T09/t09-all-tests-passed.png)

- [ ] Ảnh xác nhận GitHub Actions (`CI / test` và `CI / docker-build`) xanh (`evidence/T09/t09-ci-green.png`, *bổ sung sau khi CI chạy xong trên PR*).
- [x] Link Pull Request nhánh `feature/T09-cnf-validator` vào `develop` (đã merge): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/14

---

## 11. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages - Chomsky Normal Form).
3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* - Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 08/12/2026).
5. Tài liệu đóng góp nội bộ của nhóm: `T04-remove-epsilon.md` (TV2), `T06-remove-unit.md` (TV3), `T07-remove-useless.md` (TV5), `T08-terminal-binarization.md` (TV3).

---

## 12. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát tích hợp pipeline T01–T08, đề xuất danh mục mã lỗi `CNFViolationCode`, viết khung code `validate_cnf.py`, bộ test `test_validate_cnf.py` và biên tập tài liệu Markdown.
- **Phần tự kiểm chứng:** Đã trực tiếp kiểm tra các quy ước thiết kế (chuẩn Hopcroft, xử lý văn phạm rỗng, $V \cap \Sigma = \emptyset$), chạy `pytest` xác nhận **53/53 test T09** và **442/442 test toàn dự án** đều PASS, đối chiếu ví dụ JSON thực tế và nắm rõ logic để bảo vệ.
