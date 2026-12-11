# T16 — Kiểm thử CYK, So sánh Membership CFG vs CNF & Tổng hợp Độ phức tạp (R13, R20)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T16 |
| Người thực hiện | Phạm Đăng Khôi — TV2 |
| Nhóm công việc | Kiểm thử (`Kiểm thử & đánh giá`) |
| Nhánh GitHub | `feature/T16-test-cyk` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | **R20** (*Thiết kế bộ test CYK*), **R13** (*Độ phức tạp và giới hạn CYK*, tổng hợp từ T14 & T16) |
| Đầu ra | `tests/test_cyk.py`, `scripts/benchmark_cyk.py`, báo cáo code coverage (`pytest-cov`), file đối chiếu JFLAP `evidence/T16/jflap/t16-cyk-classic.jff`, báo cáo `T16-test-cyk.md` |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Xây dựng bộ kiểm thử tự động toàn diện `tests/test_cyk.py` cho thuật toán CYK (`T11`, `T13`, `T14`), bao phủ đầy đủ các trường hợp:
  - Chuỗi `Accepted` và `Rejected` trên văn phạm CNF chuẩn.
  - Chuỗi rỗng `""` / `"ε"` (cả khi $\varepsilon \in L(G)$ lẫn $\varepsilon \notin L(G)$).
  - Chuỗi độ dài `1` (cả `Accepted` với terminal đơn / terminal nhiều ký tự `id` lẫn `Rejected`).
  - Terminal lạ ngoài bảng chữ cái $\Sigma$, terminal thuộc $\Sigma$ nhưng không có luật sinh, và trường hợp trộn lẫn lặp nhiều vị trí.
  - Văn phạm mơ hồ có nhiều điểm chia `split` và nhiều luật khác nhau tại cùng một điểm chia.
  - Chuỗi dài (`n = 20..25`) và các văn phạm ngôn ngữ rỗng ($L(G) = \emptyset$) hoặc chỉ sinh $\varepsilon$ ($L(G) = \{\varepsilon\}$).
  - Kiểm chứng toàn bộ nội dung bảng DP, cấu trúc trace/backpointer và khả năng tái dựng lại đúng chuỗi đầu vào.
- So sánh tự động kết quả `Accepted / Rejected` trên **cùng tập chuỗi giữa CFG gốc và CNF sau chuyển đổi** bằng một bộ nhận diện độc lập (**Earley oracle**), bảo đảm tính tương đương ngôn ngữ $L(G_{\text{CFG}}) = L(G_{\text{CNF}})$.
- Đối chiếu kết quả CYK trực tiếp bằng **JFLAP 7.1** cho một tập chuỗi đại diện (Accepted và Rejected).
- Tổng hợp phân tích **độ phức tạp lý thuyết, số liệu thực nghiệm và giới hạn của thuật toán CYK** phục vụ trực tiếp mục báo cáo cuối kỳ **R13** (kết hợp phân tích từ T14 và thực nghiệm đo trên T16).

### 2.2. Phạm vi

- **Trong phạm vi T16:** Thiết kế và triển khai `tests/test_cyk.py`, chuẩn bị file mẫu JFLAP `t16-cyk-classic.jff`, chạy kiểm thử hồi quy toàn dự án, đo thời gian thực thi thực tế phục vụ R13 và lập báo cáo `T16-test-cyk.md`.
- **Ngoài phạm vi T16:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (vì kiểm thử tự động xác nhận `app/algorithms/cyk/` không có lỗi đúng đắn). Dựng cây dẫn xuất trực quan (T18), giao diện bảng CYK (T19/T20) và benchmark quy mô lớn toàn hệ thống (T23) thuộc phạm vi các task tiếp theo.

---

## 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)

Để bảo đảm tính khách quan và không rơi vào kiểm thử vòng tròn (lấy kết quả của chính CYK làm đáp án), `tests/test_cyk.py` dùng **4 cơ chế Test Oracle độc lập**:

1. **Bộ nhận diện Earley độc lập trên CFG gốc (`earley_accepts`):**
   - Cài đặt thuật toán Earley [3] kèm bước tính tập biến `nullable` và cơ chế tiến dấu chấm qua biến nullable (Aycock–Horspool), chạy trực tiếp trên **CFG tổng quát chưa chuyển CNF** (hỗ trợ đồng thời $\varepsilon$-production, đệ quy trái $E \to E + T \mid T$, chu trình đơn vị $A \to B \to A$, ký hiệu vô ích và terminal nhiều ký tự `id`/`num`/toán tử).
   - Hoàn toàn độc lập với pipeline `CFG → CNF` (T04–T09) và `run_cyk` (T11–T14).
2. **Kiểm tra toàn bộ bất biến bảng DP và backpointer (`_assert_cyk_invariants`):**
   - Khẳng định bảng có đúng $\frac{n(n+1)}{2}$ ô; với mọi ô không rỗng `table.cell(start, length)` và mọi biến `var` trong ô đó, phải tồn tại ít nhất một `CYKTraceEntry`.
   - Với trace `"terminal"`: kiểm tra `length == 1`, `token == tokens[start]`, luật `(token,) ∈ P[var]`, `split is None`.
   - Với trace `"binary"`: kiểm tra `1 <= split < length`, luật `(left_var, right_var) ∈ P[var]`, `left_var ∈ cell(start, split)`, `right_var ∈ cell(start + split, length - split)`.
3. **Đệ quy tái dựng chuỗi từ backpointer (`_reconstruct_yield`):**
   - Với mọi chuỗi `Accepted` độ dài $n \ge 1$, lần ngược đệ quy từ `(0, n, start_symbol)` theo các `CYKTraceEntry` về lá và kiểm tra dãy terminal thu được khớp chính xác `result.table.tokens`.
4. **Đếm tổng số cây dẫn xuất theo số Catalan (`_count_parse_trees`):**
   - Với văn phạm mơ hồ chuẩn $S \to S S \mid a$, tổng số cây dẫn xuất khác nhau đọc ra từ đồ thị trace tại `(0, n, "S")` phải bằng đúng số Catalan $C_{n-1} = \frac{1}{n}\binom{2n-2}{n-1}$ (`1, 1, 2, 5, 14, 42` ứng với $n = 1..6$).

---

## 4. Ma trận kiểm thử CYK (phục vụ R20)

File `tests/test_cyk.py` gồm **7 lớp kiểm thử** với tổng cộng **73 ca kiểm thử tự động** (`73/73 PASS` trong `0.47s`).

### 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`

| Nhóm kiểm thử (Class) | Phân loại | Số test | Nội dung bao phủ chính | Kết quả |
|---|---|---:|---|---|
| `TestCYKBasicMembership` | Hợp lệ / Biên / Lỗi token | 17 | Accepted/Rejected văn phạm kinh điển (11 chuỗi), độ dài 1 (Accepted & Rejected), chuỗi rỗng `""`/`"ε"`, terminal lạ ngoài $\Sigma$ và thuộc $\Sigma$ không có producer | **17/17 PASS** |
| `TestCYKDPTableAndTrace` | Cấu trúc DP & Trace | 3 | So khớp chính xác 15/15 ô bảng DP cho `baaba`, kiểm tra mọi trace ở `(0, 5, "S")` và ô nội bộ `(1, 4)` có `start > 0`, xác minh chuỗi bị từ chối vẫn điền đúng các đoạn con hợp lệ | **3/3 PASS** |
| `TestCYKAmbiguityAndMultipleDerivations` | Mơ hồ & Đa dẫn xuất | 8 | $S \to S S \mid a$ với $n = 1..6$ khớp số split `n - 1` và số cây Catalan $C_{n-1}$, 2 luật khác nhau cùng 1 điểm chia (`S -> AB \| CD`), biểu thức số học mơ hồ `E -> E+E \| E*E \| id` sau CNF | **8/8 PASS** |
| `TestCYKLongStringsAndEmptyLanguages` | Chuỗi dài & Biên ngôn ngữ | 6 | Chuỗi dài $a^{12}b^{12}$ ($n=24$), ngoặc cân bằng ($n=20$), biểu thức số học (`21` token), chuỗi mơ hồ ($n=25$), ngôn ngữ rỗng ($L=\emptyset$) và ngôn ngữ chỉ sinh $\varepsilon$ ($L=\{\varepsilon\}$) | **6/6 PASS** |
| `TestCFGvsCNFMembershipEquivalence` | So sánh CFG gốc vs CNF | 12 | Kiểm chứng Earley oracle; đối chiếu 8 văn phạm CFG đa dạng (75 cặp chuỗi có chọn lọc) và vét cạn 381 phép kiểm tra độ dài `0..6` trên $\{a,b\}$ | **12/12 PASS** |
| `TestCYKContractsAndDeterminism` | Hợp đồng API & Bất biến | 21 | Nhận `tuple` & alias `runCYK`, từ chối 8 dạng `tokens` sai kiểu/rỗng, từ chối 4 dạng `word` không phải `str`, từ chối đủ 6 lỗi phi CNF lớn, bất biến đầu vào, determinism 3 lần & JSON, đồng nhất với `initialize_cyk` | **21/21 PASS** |
| `TestCYKComplexitySanity` | Kiểm chứng hình học & End-to-end | 6 | Tổng số ô bảng luôn đúng $\frac{n(n+1)}{2}$ với $n \in \{0, 1, 5, 10, 20\}$; kiểm chứng vòng tròn `convert_cfg_text → run_cyk_word` | **6/6 PASS** |
| **Tổng cộng (`tests/test_cyk.py`)** | **Toàn bộ R20** | **73** | **Phủ đủ các nhóm kịch bản yêu cầu (code coverage đo riêng ở Mục 7.2)** | **73/73 PASS** |

### 4.2. Chi tiết các hạng mục kiểm thử trọng tâm (Expected / Actual / Pass–Fail)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-CYK01` | Hợp lệ | Văn phạm kinh điển (`S→AB\|BC`, `A→BA\|a`, `B→CC\|b`, `C→AB\|a`) với 4 chuỗi thuộc ngôn ngữ (`baaba`, `bab`, `ab`, `ba`) và 7 chuỗi ngoài ngôn ngữ (`""`, `a`, `b`, `aba`, `aab`, `baabb`, `bbbbb`) | 4 chuỗi `Accepted` (tái dựng được chuỗi gốc từ backpointer), 7 chuỗi `Rejected`, thỏa bất biến DP/trace | 11/11 ca khớp chính xác | **PASS** |
| `TC-CYK02` | Biên (độ dài 1) | `S -> a \| A B`, `A -> a`, `B -> b` với `["a"]` & `["b"]`; và `S -> id` với `"id"` | `["a"]` → `Accepted` (`cell(0,1)={"S","A"}`, tái dựng `("a",)`); `["b"]` → `Rejected` (`cell(0,1)={"B"}`); `"id"` → `Accepted` (`tokens=("id",)`) | Khớp hoàn toàn cả Accepted và Rejected | **PASS** |
| `TC-CYK03` | Biên (chuỗi rỗng) | Chuỗi `""`, `"   "`, `"ε"`, `"  ε  "` trên 2 CNF: có `S0 -> ε` và không có `ε` | Có `S0 -> ε` → `Accepted`, bảng kích thước `0`; không có `ε` → `Rejected`, bảng kích thước `0` | 4/4 dạng chuỗi rỗng khớp chính xác | **PASS** |
| `TC-CYK04` | Lỗi token | CNF `S -> A A \| a`, `A -> a`, `Σ={a, z}` (`z` thuộc `Σ` nhưng thiếu producer; `x` ngoài `Σ`) chạy trên `["a", "z", "x", "z"]` | `Accepted=False`, `unknown_tokens=("z", "x", "z")`, `tokens_not_in_grammar=("x",)`, `tokens_without_producer=("z", "z")`, `cell(0,1)={"S","A"}`, các ô vị trí `1,2,3` rỗng | Phân loại đúng cả 3 trường và 4 ô cơ sở | **PASS** |
| `TC-CYK05` | Bảng DP & Trace | Chuỗi `baaba` trên văn phạm kinh điển | Khớp đủ 15/15 ô của 5 hàng DP; `(0,5,"S")` có đủ 2 trace (`split=1: S→BC` và `split=2: S→AB`); `(1,4)` có `S` với `split ∈ {1,3}`, `A` với `{2,3}`, `C` với `{1}` | Khớp toàn bộ bảng và mọi tọa độ `split` tương đối | **PASS** |
| `TC-CYK06` | Mơ hồ (Catalan) | `S -> S S \| a` với $w = a^n$, $n \in \{1..6\}$ | Ô đỉnh có đúng `n - 1` điểm chia; tổng cây dẫn xuất đọc từ trace bằng $C_{n-1} \in \{1, 1, 2, 5, 14, 42\}$ | 6/6 độ dài khớp chính xác số Catalan | **PASS** |
| `TC-CYK07` | Mơ hồ cùng split | `S -> A B \| C D`, `A -> a`, `C -> a`, `B -> b`, `D -> b` với `["a", "b"]` | `traces_for(0, 2, "S")` lưu đủ 2 entry cùng `split=1` với `rule_rhs` là `("A","B")` và `("C","D")` | Bảo toàn đủ cả 2 luật tại cùng `split=1` | **PASS** |
| `TC-CYK08` | Chuỗi dài | $a^{12}b^{12}$ ($n=24$), ngoặc cân bằng ($n=20$), biểu thức số học (`21` token), chuỗi mơ hồ $a^{25}$ ($n=25$) kèm biến thể sai | Chuỗi hợp lệ `Accepted` và tái dựng đúng dãy token; biến thể sai `Rejected` | 4/4 nhóm chuỗi dài khớp hoàn toàn | **PASS** |
| `TC-CYK09` | Biên ngôn ngữ | `Grammar()` rỗng, CNF `productions={}`, CNF chỉ có `S -> S S`, và CNF `L={ε}` | 3 văn phạm ngôn ngữ rỗng trả `Rejected` với mọi chuỗi (kể cả `""`); `L={ε}` chỉ `Accepted` với `""` | Khớp hoàn toàn | **PASS** |
| `TC-CYK10` | Hợp đồng & Bất biến | 8 dạng `tokens` sai, 4 dạng `word` sai, 6 lỗi phi CNF (`UNIT_PRODUCTION`, `EPSILON_NOT_START`, `TERMINAL_IN_BINARY`, `LONG_RHS`, `OVERLAPPING_SYMBOL_SETS`, `START_ON_RHS_WITH_EPSILON`), bất biến & determinism 3 lần | Đúng ngoại lệ `TypeError`/`ValueError` kèm mã vi phạm; input không bị mutate; `json.dumps(to_dict())` trùng khớp 3/3 lần | 21/21 ca PASS | **PASS** |

---

## 5. Báo cáo so sánh Membership giữa CFG gốc và CNF sau chuyển đổi

Để kiểm chứng rằng toàn bộ pipeline `CFG → CNF` (T04 → T06 → T07 → T08 → T09) bảo toàn chính xác ngôn ngữ khi chạy CYK, T16 chạy so sánh trực tiếp giữa **Earley trên CFG gốc** và **CYK trên CNF sau chuyển đổi** trên **8 văn phạm CFG đa dạng** (bao gồm cả 3 trường hợp start symbol theo chuẩn Hopcroft, đệ quy trái, toán tử, terminal nhiều ký tự, chu trình đơn vị và ngôn ngữ rỗng):

| Mã VP | Văn phạm CFG gốc | Đặc trưng kiểm thử | Trước CNF (`\|V\|`, `\|P\|`) | Sau CNF (`\|V\|`, `\|P\|`, Start) | Số chuỗi thử (Acc / Rej) | Tỷ lệ khớp CFG vs CNF | Thời gian chạy |
|---|---|---|---:|---|---:|---:|---:|
| `G1` | `S -> a S b \| a b` | $a^n b^n\ (n \ge 1)$, TH1 Hopcroft (không tạo `S0`) | `1`, `2` | `4`, `5`, `S` | 11 (4 / 7) | **11/11 (100%)** | `0.90 ms` |
| `G2` | `S -> a S b \| ε` | $a^n b^n\ (n \ge 0)$, TH3 Hopcroft (tạo `S0 -> S \| ε`) | `1`, `2` | `6`, `9`, `S0` | 10 (4 / 6) | **10/10 (100%)** | `0.66 ms` |
| `G3` | `S -> a A b \| B \| ε; A -> a A \| a; B -> C; C -> c; U -> z` | Tổng hợp `ε` + unit + useless, TH2 Hopcroft (giữ `S -> ε`) | `5`, `8` | `5`, `8`, `S` | 11 (5 / 6) | **11/11 (100%)** | `1.05 ms` |
| `G4` | `E -> E + T \| T; T -> T * F \| F; F -> ( E ) \| id \| num` | Đệ quy trái, toán tử `+ * ( )`, terminal nhiều ký tự `id`/`num` | `3`, `7` | `13`, `22`, `E` | 12 (6 / 6) | **12/12 (100%)** | `1.55 ms` |
| `G5` | `S -> ( S ) \| S S \| ε` | Ngôn ngữ ngoặc cân bằng Dyck mơ hồ + `S0` | `1`, `3` | `6`, `11`, `S0` | 11 (6 / 5) | **11/11 (100%)** | `1.08 ms` |
| `G6` | `S -> a S a \| b S b \| a \| b \| ε` | Palindrome trên $\{a, b\}$ + `S0` | `1`, `5` | `8`, `19`, `S0` | 12 (9 / 3) | **12/12 (100%)** | `1.35 ms` |
| `G7` | `S -> A; A -> B \| a; B -> A \| ε` | Chu trình unit $A \leftrightarrow B$ kết hợp nullable gián tiếp | `3`, `5` | `1`, `2`, `S` | 4 (2 / 2) | **4/4 (100%)** | `0.20 ms` |
| `G8` | `S -> A; A -> B; B -> A` | Chu trình vô ích không sinh chuỗi ($L(G) = \emptyset$) | `3`, `3` | `1`, `0`, `S` | 4 (0 / 4) | **4/4 (100%)** | `0.07 ms` |
| **Tổng** | **8 văn phạm đa dạng** | **Đủ mọi bước của pipeline CNF + CYK** | — | — | **75 (36 / 39)** | **75/75 (100%)** | **6.86 ms** |

Ngoài 75 cặp có chọn lọc, `test_exhaustive_binary_strings_length_0_to_6_match_cfg_cnf_and_math` kiểm tra **vét cạn toàn bộ $2^0 + 2^1 + \dots + 2^6 = 127$ chuỗi nhị phân độ dài $0..6$** trên 3 văn phạm (`G1`, `G2`, `G6` — tổng cộng **381 phép so sánh 3 chiều** giữa hàm đặc trưng toán học, Earley trên CFG gốc và CYK trên CNF): **khớp 381/381 (100%)**, không xuất hiện bất kỳ sai lệch nào.

---

## 6. Tổng hợp độ phức tạp và giới hạn thuật toán CYK (phục vụ R13)

Mục này tổng hợp phân tích cấu trúc thuật toán từ **T14** (`docs/contributions/TV1/T14-cyk-core.md`, `app/algorithms/cyk/core.py`) cùng số liệu đo thực nghiệm trực tiếp trong **T16**.

### 6.1. Độ phức tạp thời gian: Lý thuyết vs Cài đặt thực tế

Với chuỗi đầu vào $w$ độ dài $n = |w|$ và văn phạm CNF $G = (V, \Sigma, P, S)$:

1. **Bước tiền xử lý lập chỉ mục (`build_cnf_index` — T11) và khởi tạo hàng cơ sở (`initialize_cyk` — T13):**
   - Duyệt toàn bộ tập luật để xây `terminal_index` và `pair_index` tốn $O(|P|)$.
   - Khởi tạo bảng tam giác gồm $\frac{n(n+1)}{2}$ ô và điền hàng cơ sở độ dài $1$ tốn $O(n^2 + n \cdot |V|)$.
2. **Vòng lặp quy hoạch động chính (`run_cyk` — T14):**
   - Số bộ ba `(length, start, split)` được duyệt là:
     $$\sum_{l=2}^{n} (n - l + 1)(l - 1) = \frac{(n - 1)n(n + 1)}{6} = \Theta(n^3)$$
   - **Theo phân tích sách giáo khoa [1], [2]:** nếu tại mỗi bộ ba duyệt toàn bộ các luật nhị phân trong $P$, thời gian là $O(n^3 \cdot |P|)$.
   - **Theo cài đặt lập chỉ mục `pairIndex` trong dự án (T11 + T14):** tại mỗi bộ ba `(length, start, split)`, thuật toán chỉ duyệt các cặp `(B, C) ∈ cell(start, split) × cell(start + split, length - split)` và tra cứu bảng băm `pair_index[(B, C)]` trong $O(1)$ trung bình. Đặt $m \le |V|$ là số biến tối đa trong một ô và $k \le |V|$ là số biến tối đa sinh cùng một cặp `(B, C)`, chi phí tra cứu và điền bảng là $O(n^3 \cdot m^2 \cdot k)$ (nhanh hơn rõ rệt khi bảng thưa, $m \ll |V|$). Trong trường hợp xấu nhất khi mọi ô chứa nhiều biến, cận trên vẫn bị chặn bởi $O(n^3 \cdot |P|)$ cho phần điền tập biến (vì mỗi luật $A \to BC \in P$ chỉ kích hoạt tối đa 1 lần cho mỗi bộ ba `(length, start, split)`).
3. **Chi phí phụ do bảo đảm tính xác định và ghi nhận `trace` trong `app/algorithms/cyk/core.py`:**
   - Gọi `sorted(left_cell)`, `sorted(right_cell)`, `sorted(producers)` (dòng 104, 105, 110) để bảo đảm thứ tự JSON ổn định.
   - Gọi `rule_index.variables_for_pair(...)` tạo bản sao `set(...)` ở mỗi cặp `(B, C)` (`rule_index.py:41`).
   - Dòng 126 `core.py` thực hiện `if entry not in entries:` (duyệt tuyến tính trên danh sách `entries` của ô `(start, length, variable)`). Với văn phạm không mơ hồ (`len(entries) <= 1`), chi phí là $O(1)$; nhưng với văn phạm mơ hồ dày (`S -> S S | a`), `len(entries)` tăng theo $O(l)$, làm vòng kiểm tra trùng trong mỗi ô tăng thành $O(l^2)$ và đẩy tổng thời gian vùng chuỗi dài lên $O(n^4)$ dù thực tế mỗi bộ `(split, left_variable, right_variable, variable)` vốn đã duy nhất.

### 6.2. Độ phức tạp bộ nhớ

- **Bảng DP tam giác:** Có đúng $\frac{n(n+1)}{2}$ ô, mỗi ô lưu tập con các biến $\subseteq V$, nên bộ nhớ bảng là $O(n^2 \cdot |V|)$.
- **Cấu trúc `trace/backpointer`:** Mỗi khóa `(start, length, variable)` lưu danh sách các cách chia hợp lệ (dạng *packed parse forest*). Trong trường hợp xấu nhất trên văn phạm mơ hồ dày, mỗi ô độ dài $l$ có tối đa $l - 1$ điểm chia và $|V|^2$ cặp biến con cho mỗi biến cha, nên tổng số `CYKTraceEntry` là $O(n^3 \cdot |V|^3)$. Điểm mạnh của cấu trúc này là nén toàn bộ số cây dẫn xuất tăng theo hàm mũ (số Catalan $C_{n-1} = \Theta(4^n / n^{3/2})$) vào dung lượng đa thức $O(n^3 \cdot |V|^3)$.

### 6.3. Ảnh hưởng của bước chuyển CFG → CNF lên kích thước văn phạm

Vì CYK tỷ lệ trực tiếp với kích thước văn phạm CNF (`|V|`, `|P|`), bước chuyển đổi CFG → CNF tác động mạnh lên hệ số hằng của CYK. Từ bảng số liệu đo thật ở Mục 5:
- Văn phạm đơn giản như `G1` tăng từ `(|V|=1, |P|=2)` lên `(|V|=4, |P|=5)` (`2.5×` số luật).
- Văn phạm biểu thức số học `G4` (chứa nhiều luật dài 3 ký tự và toán tử) tăng từ `(|V|=3, |P|=7)` lên `(|V|=13, |P|=22)` (`3.14×` số luật, `4.33×` số biến).
- Văn phạm palindrome `G6` tăng từ `(|V|=1, |P|=5)` lên `(|V|=8, |P|=19)` (`3.80×` số luật).
- Riêng trường hợp có $k$ biến nullable liên tiếp trong cùng một luật (như `S -> A B C D` ở T05), bước `removeEpsilon` có thể làm số luật tăng theo hàm mũ $O(2^k)$ trước khi đưa vào CYK.

### 6.4. Số liệu đo thời gian chạy thực tế theo độ dài `n` (tái lập bằng script)

Số liệu được đo trực tiếp bằng script [scripts/benchmark_cyk.py](../../../scripts/benchmark_cyk.py) (môi trường Windows 11, Python `3.13.7` trong `.venv`, cấu hình `warmup=1`, `runs=5`, lấy trung vị `statistics.median`):

```powershell
.venv\Scripts\python.exe scripts/benchmark_cyk.py --warmup 1 --runs 5
```

| Văn phạm CNF thử nghiệm | Độ dài `n` | Số ô $\frac{n(n+1)}{2}$ | Số `CYKTraceEntry` | Thời gian trung vị (ms) | Tỷ lệ tăng khi gấp đôi `n` |
|---|---:|---:|---:|---:|---|
| **Không mơ hồ** `a^k b^k` CNF (`\|V\|=4, \|P\|=5`) | 6 | 21 | 11 | 0.080 | — |
| (`S -> a S b \| a b`, chuỗi $a^{n/2}b^{n/2}$) | 10 | 55 | 19 | 0.189 | — |
| | 16 | 136 | 31 | 0.544 | — |
| | 20 | 210 | 39 | 0.890 | `20 → 40`: **7.57×** (sát $2^3 = 8\times$) |
| | 24 | 300 | 47 | 1.537 | — |
| | 30 | 465 | 59 | 2.905 | — |
| | 40 | 820 | 79 | 6.736 | — |
| **Biểu thức số học** CNF (`\|V\|=13, \|P\|=22`) | 5 | 15 | 19 | 0.130 | — |
| (`id + num * id + ...`, độ dài `2k - 1`) | 11 | 66 | 49 | 0.340 | — |
| | 19 | 190 | 105 | 1.168 | `19 → 39`: **6.49×** (gần $2^3 = 8\times$) |
| | 29 | 435 | 199 | 3.064 | — |
| | 39 | 780 | 315 | 7.587 | — |
| **Mơ hồ dày** `S -> S S \| a` (`\|V\|=1, \|P\|=2`) | 5 | 15 | 25 | 0.100 | — |
| (chuỗi $a^n$) | 10 | 55 | 175 | 0.555 | `5 → 10`: **5.56×** |
| | 15 | 120 | 575 | 2.196 | — |
| | 20 | 210 | 1,350 | 5.775 | `10 → 20`: **10.41×** |
| | 25 | 325 | 2,625 | 14.548 | — |
| | 30 | 465 | 4,525 | 32.735 | — |
| | 40 | 820 | 10,700 | 70.979 | `20 → 40`: **12.29×** (ảnh hưởng `entry not in entries`) |

> *Nhận xét từ số liệu thực nghiệm:* Với hai văn phạm thực tế ít mơ hồ (`a^k b^k` và biểu thức số học), khi độ dài chuỗi tăng gấp đôi (`20 → 40` và `19 → 39`), thời gian chạy tăng khoảng `6.5–7.6×` (sát với lý thuyết $2^3 = 8\times$ của $O(n^3)$) và chỉ mất khoảng `6.7–7.6 ms` ở $n \approx 40$. Ngược lại, trên văn phạm mơ hồ cực đại `S -> S S | a`, tại `n = 40` tổng số trace lên tới `10,700` bản ghi và thời gian nhảy `12.29×` (vượt $8\times$) do phép kiểm tra trùng tuyến tính `if entry not in entries:` tại `core.py:126`. *(Thời gian tuyệt đối dao động nhẹ giữa các lần chạy theo tải CPU, nhưng tỷ lệ tăng trưởng và số lượng `cells` / `traces` là bất biến.)*

### 6.5. Giới hạn thực tế của CYK và hệ thống hiện tại

1. **Bắt buộc văn phạm đầu vào đạt chuẩn CNF:** CYK không chạy trực tiếp trên CFG tùy ý; mọi đầu vào đều phải đi qua 5 bước chuyển đổi CNF, làm tăng `|V|`, `|P|` và khiến cấu trúc cây dẫn xuất CNF khác với cây dẫn xuất CFG ban đầu.
2. **Hạn chế mở rộng theo độ dài chuỗi $n$:** Với độ phức tạp $O(n^3)$ về thời gian và $O(n^2 \cdot |V|)$ về bộ nhớ bảng DP, CYK rất phù hợp cho minh họa học thuật và chuỗi ngắn/vừa ($n \le 40\text{–}50$), nhưng không thích hợp để phân tích tệp mã nguồn hàng nghìn token như trình biên dịch thực tế (thường dùng LL/LR với độ phức tạp tuyến tính $O(n)$).
3. **Bùng nổ trace và cây dẫn xuất trên văn phạm mơ hồ:** Dù bảng DP vẫn gọn trong $O(n^2 |V|)$, số backpointer tăng theo $O(n^3)$ và số cây dẫn xuất tăng theo số Catalan $C_{n-1}$. Do đó các bước trực quan hóa sau (T18/T20) chỉ nên dựng 1 hoặc một số ít cây đại diện thay vì liệt kê toàn bộ cây.
4. **Ngoại lệ chuỗi rỗng $\varepsilon$:** Vòng lặp chính của CYK chỉ xử lý chuỗi độ dài $n \ge 1$; chuỗi rỗng được kiểm tra riêng qua luật `S -> ε` (hoặc `S0 -> ε`) ở bước kết luận.

---

## 7. Kết quả chạy kiểm thử tự động & Phân tích lỗi / khoảng trống

### 7.1. Lệnh chạy kiểm thử và kết quả toàn dự án

Chạy riêng bộ test T16 và toàn dự án trong môi trường ảo `.venv` (Windows, Python `3.13.7`, Pytest `9.2.0`):

```powershell
.venv\Scripts\python.exe -m pytest -v tests/test_cyk.py
.venv\Scripts\python.exe -m pytest -v tests/test_cyk_initialization.py tests/test_cyk_core.py tests/test_cyk.py
.venv\Scripts\python.exe -m pytest -q
```

| File kiểm thử | Task | Số test | PASS | FAIL |
|---|---|---:|---:|---:|
| `tests/test_app.py` | T01 | 4 | 4 | 0 |
| `tests/test_parser.py` | T02 | 46 | 46 | 0 |
| `tests/test_parser_errors.py` | T03 | 60 | 60 | 0 |
| `tests/test_remove_epsilon.py` | T04 | 53 | 53 | 0 |
| `tests/test_parser_epsilon.py` | T05 | 80 | 80 | 0 |
| `tests/test_cnf_unit.py` | T06 | 20 | 20 | 0 |
| `tests/test_remove_useless.py` | T07 | 70 | 70 | 0 |
| `tests/test_cnf_binarize.py` | T08 | 21 | 21 | 0 |
| `tests/test_validate_cnf.py` | T09 | 53 | 53 | 0 |
| `tests/test_input_ui.py` | T10 | 17 | 17 | 0 |
| `tests/test_tokenizer_cnf_sync.py` | Fix sync | 36 | 36 | 0 |
| `tests/test_cnf_rule_index.py` | T11 | 24 | 24 | 0 |
| `tests/test_cnf_diagnostics.py` | T12 | 46 | 46 | 0 |
| `tests/test_cyk_initialization.py` | T13 | 23 | 23 | 0 |
| `tests/test_cyk_core.py` | T14 | 27 | 27 | 0 |
| `tests/test_cnf_pipeline_integration.py` | T15 | 28 | 28 | 0 |
| **`tests/test_cyk.py`** | **T16 (TV2)** | **73** | **73** | **0** |
| **Tổng toàn dự án** | **T01–T16** | **681** | **681** | **0** |

- Riêng `tests/test_cyk.py`: **73 passed / 0 failed** (`0.47s`).
- Nhóm test CYK (`T13 + T14 + T16`): **123 passed / 0 failed** (`0.69s`).
- Toàn bộ dự án (`pytest`): **681 passed / 0 failed** (`1.20s`), không phát hiện lỗi hồi quy ở bất kỳ task nào từ T01–T15.

### 7.2. Báo cáo độ phủ mã nguồn (Code Coverage — `pytest-cov`)

Đo trực tiếp trên gói `app/algorithms/cyk` bằng `pytest-cov==7.1.0` (`coverage==7.18.0`, đã bổ sung vào `requirements.txt`):

```powershell
# Coverage theo toàn bộ bộ test thuộc mô-đun CYK (T11 + T13 + T14 + T16 = 147 tests)
.venv\Scripts\python.exe -m pytest --cov=app.algorithms.cyk --cov-branch --cov-report=term-missing tests/test_cnf_rule_index.py tests/test_cyk_initialization.py tests/test_cyk_core.py tests/test_cyk.py

# Coverage khi chỉ chạy riêng file tests/test_cyk.py (73 tests)
.venv\Scripts\python.exe -m pytest --cov=app.algorithms.cyk --cov-branch --cov-report=term-missing tests/test_cyk.py
```

**Bảng 1 — Code coverage trên toàn nhóm test CYK (`T11 + T13 + T14 + T16`, 147 tests):**

| Module (`app/algorithms/cyk/`) | Statements | Miss | Branch | BrPart | Cover (%) | Missing |
|---|---:|---:|---:|---:|---:|---|
| `__init__.py` | 4 | 0 | 0 | 0 | **100%** | — |
| `core.py` | 55 | 0 | 20 | 1 | **99%** | `126->110` |
| `initialization.py` | 96 | 0 | 26 | 0 | **100%** | — |
| `rule_index.py` | 38 | 0 | 12 | 0 | **100%** | — |
| **Tổng (`app/algorithms/cyk`)** | **193** | **0** | **58** | **1** | **99%** | `core.py:126->110` |

- **Statement coverage:** **193 / 193 (100%)**, 0 dòng chưa chạy.
- **Line + Branch coverage:** **99%**, chỉ còn duy nhất 1 nhánh bán phần `core.py:126->110` (nhánh `False` của `if entry not in entries:`). Nhánh này không bao giờ xảy ra về mặt toán học vì các vòng lặp duyệt tập `set` nên mỗi bộ `(split, left_variable, right_variable, variable)` vốn đã duy nhất — kết quả coverage đồng thời xác nhận trực tiếp nhận xét hiệu năng ở Mục 6.1.

**Bảng 2 — Code coverage khi chỉ chạy riêng `tests/test_cyk.py` (73 tests):**

| Module (`app/algorithms/cyk/`) | Statements | Miss | Branch | BrPart | Cover (%) | Missing |
|---|---:|---:|---:|---:|---:|---|
| `__init__.py` | 4 | 0 | 0 | 0 | **100%** | — |
| `core.py` | 55 | 1 | 20 | 2 | **96%** | `126->110`, `149` |
| `initialization.py` | 96 | 4 | 26 | 4 | **93%** | `96`, `98`, `100`, `102` |
| `rule_index.py` | 38 | 4 | 12 | 1 | **90%** | `25`, `31`, `46`, `71` |
| **Tổng (`tests/test_cyk.py` độc lập)** | **193** | **9** | **58** | **7** | **94%** | — |

*(9 dòng không chạy khi đứng riêng là các kiểm tra lỗi biên tọa độ `CYKTable.cell()` dòng `96, 98, 100, 102` thuộc unit test T13, các alias/export `CNFRuleIndex` dòng `25, 31, 46, 71` thuộc unit test T11 và kiểm tra sai kiểu `Grammar` dòng `149` thuộc T14.)*

### 7.3. Lỗi phát hiện, khoảng trống coverage và lưu ý tích hợp

- **Lỗi mã nguồn sản phẩm (`app/algorithms/cyk/`):** Không phát hiện lỗi đúng đắn (correctness bug) nào trong T11, T13 và T14.
- **Lỗi kỳ vọng tự phát hiện trong quá trình viết test T16 (đã sửa triệt để):**
  1. Ở lần chạy đầu của `test_trace_entries_for_baaba_top_cell_and_nonzero_start`, kỳ vọng ban đầu nhầm rằng ô đỉnh `(0, 5, "S")` của `baaba` chỉ có 1 điểm chia (`split=1`) và `(1, 4, "C")` có `{1, 3}`. Đối chiếu lại bằng bảng DP cho thấy `(0, 5, "S")` thực sự có **2 cách sinh hợp lệ** (`split=1` qua `S -> BC` và `split=2` qua `S -> AB`), còn tại `(1, 4)` biến có `{1, 3}` là `S` (`S -> AB` ở `split=1` và `S -> BC` ở `split=3`), `A` có `{2, 3}` và `C` có `{1}`. Test đã được cập nhật kiểm tra đủ cả 2 trace ở ô đỉnh và cả 3 biến tại `(1, 4)`.
  2. Ở `test_long_arithmetic_expression_21_tokens`, chuỗi mẫu ban đầu mới có 19 token thay vì 21; đã bổ sung `+ num` ở cuối để khớp chính xác `table.size == 21`.
- **Khoảng trống coverage đã được lấp đầy bởi T16:**
  - Trong `tests/test_cyk_core.py` (T14), hàm `test_accepts_single_terminal_word` thực tế đang kiểm tra chuỗi độ dài 1 bị `Rejected` (`S -> a` với `["b"]`). T16 (`test_single_token_word_accepted_and_rejected`) bổ sung đầy đủ cả ca độ dài 1 `Accepted` (terminal đơn và terminal nhiều ký tự `id`) lẫn `Rejected`.
- **Lưu ý tối ưu hiệu năng cho T23 (thực nghiệm) và tích hợp T17/T18/T20:**
  - Nếu T23 benchmark chuỗi dài ($n \ge 50$) trên văn phạm mơ hồ, nên xem xét bỏ `if entry not in entries:` ở `core.py:126` (hoặc dùng tập kiểm tra $O(1)$) và tránh copy `set(...)` lặp ở `rule_index.py:41` để đưa thời gian về đúng $O(n^3)$.
  - T17 có thể khai thác trực tiếp `tokens_not_in_grammar` và `tokens_without_producer` đã được T16 kiểm chứng khi trộn lẫn trong cùng một chuỗi.
  - T18 khi dựng cây dẫn xuất cần xử lý trường hợp đa backpointer (nhiều `split` hoặc nhiều luật cùng `split`) bằng cách chọn nhánh xác định hoặc giới hạn số cây hiển thị.

---

## 8. Đối chiếu JFLAP cá nhân (TV2)

Văn phạm CNF kinh điển dùng để đối chiếu trực tiếp bằng **JFLAP 7.1** (lưu tại `docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff`):

```text
S → AB | BC
A → BA | a
B → CC | b
C → AB | a
```

Cách chạy đối chiếu trên JFLAP 7.1: mở file `t16-cyk-classic.jff` → chọn `Input → Multiple Brute Force Parse` → nhập 5 chuỗi bên dưới → nhấn `Run Inputs`:

| STT | Chuỗi kiểm tra | Kết quả chương trình (`run_cyk`) | Kết quả thực tế trên JFLAP 7.1 | Trạng thái đối chiếu |
|---:|---|---|---|---|
| 1 | `baaba` | **Accepted** (`S ∈ cell(0, 5)`, 2 nhánh ở ô đỉnh) | **Accept** (`140 nodes generated`) | **Khớp 100%** |
| 2 | `bab` | **Accepted** (`S ∈ cell(0, 3)`) | **Accept** | **Khớp 100%** |
| 3 | `aab` | **Rejected** (`cell(0, 3) = {B}`, không chứa `S`) | **Reject** | **Khớp 100%** |
| 4 | `baabb` | **Rejected** (`S ∉ cell(0, 5)`) | **Reject** | **Khớp 100%** |
| 5 | `b` | **Rejected** (`cell(0, 1) = {B}`, không chứa `S`) | **Reject** | **Khớp 100%** |

Kết quả đối chiếu trên **JFLAP 7.1** trùng khớp **5/5 chuỗi (100%)** với kết quả của `run_cyk`.

---

## 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. **Cách chứng minh CFG gốc và CNF sau chuyển đổi có cùng ngôn ngữ trong kiểm thử tự động:** Giải thích cơ chế *Test Oracle* độc lập bằng thuật toán Earley (`earley_accepts`) chạy trực tiếp trên CFG thô (hỗ trợ cả `ε`, đệ quy trái, chu trình đơn vị) rồi đối chiếu với `run_cyk` trên CNF qua 8 văn phạm (75 cặp chọn lọc + 381 phép kiểm tra vét cạn độ dài `0..6`).
2. **Cách xác minh bảng DP và backpointer đúng mà không phụ thuộc cảm tính:** Trình bày 3 tầng kiểm chứng trong T16: (i) đối chiếu từng ô trong 15/15 ô của `baaba`, (ii) kiểm tra bất biến toàn bảng `_assert_cyk_invariants` kèm tái dựng chuỗi gốc `_reconstruct_yield`, và (iii) kiểm tra số lượng cây dẫn xuất văn phạm mơ hồ $S \to SS \mid a$ khớp chính xác số Catalan $C_{n-1}$.
3. **Giải thích độ phức tạp và giới hạn CYK (R13):** Phân biệt mô hình sách giáo khoa $O(n^3 |P|)$ và mô hình lập chỉ mục `pairIndex` $O(n^3 \cdot m^2 \cdot k)$, phân tích bộ nhớ bảng $O(n^2 |V|)$ vs `trace` $O(n^3 |V|^3)$, ảnh hưởng của việc phình luật sau CNF và dẫn chứng bảng đo thực tế từ `scripts/benchmark_cyk.py` (vì sao `a^k b^k` tăng `7.57×` còn `S -> SS | a` tăng `12.29×` khi `n` tăng từ `20 → 40`, và vì sao nhánh `core.py:126->110` là nhánh chết khi đo bằng `pytest-cov`).
4. **Giải thích quy ước `split` tương đối:** Minh họa bằng ô `(1, 4)` của chuỗi `baaba` (`start = 1 > 0`, `split = 1` chia thành `(1, 1)` và `(2, 3)`).

---

## 10. Minh chứng

- [x] Ảnh đối chiếu 5 chuỗi (`baaba`, `bab`, `aab`, `baabb`, `b`) trên JFLAP 7.1 (**5/5 khớp**):

  ![T16 JFLAP verification result](evidence/T16/t16-jflap-result.png)

- [x] Ảnh chụp terminal chạy riêng bộ test T16 (`pytest -v tests/test_cyk.py` — **73 passed**):

  ![T16 task tests passed](evidence/T16/t16-task-tests-passed.png)

- [x] Ảnh chụp terminal chạy toàn dự án (`pytest` — **681 passed**):

  ![T16 all tests passed](evidence/T16/t16-all-tests-passed.png)

- [x] Ảnh chụp báo cáo code coverage thật bằng `pytest-cov` (**147 passed**, **100% statement / 99% line+branch** cho `app/algorithms/cyk`):

  ![T16 CYK code coverage](evidence/T16/t16-coverage.png)

- [x] Xác nhận GitHub Actions xanh (`CI / test` và `CI / docker-build`, run #97 của PR #30): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30/checks
- [x] Link Pull Request nhánh `feature/T16-test-cyk` vào `develop` (đã duyệt & merge): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30

---

## 11. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Mục 7.4.4: Testing Membership in a CFL — CYK Algorithm).
3. Earley, J. (1970). An Efficient Context-Free Parsing Algorithm. *Communications of the ACM*, 13(2), 94–102.
4. Rodger, S. H., & Finley, T. W. (2006). *JFLAP: An Interactive Formal Languages and Automata Package*. Jones & Bartlett Learning. (JFLAP 7.1 — Brute Force Parse).
5. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. Truy cập tại https://docs.pytest.org/.
6. Tài liệu đóng góp nội bộ của nhóm: `docs/contributions/TV1/T11-cnf-rule-index.md`, `docs/contributions/TV1/T13-cyk-init.md`, `docs/contributions/TV1/T14-cyk-core.md`, `docs/contributions/TV1/T15-test-cnf.md`.

---

## 12. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát mã nguồn `app/algorithms/cyk/`, thiết kế bộ nhận diện Earley oracle và các hàm kiểm tra bất biến DP/trace trong `tests/test_cyk.py`, lập script đo thời gian chạy phục vụ R13 và biên tập báo cáo `T16-test-cyk.md`.
- **Phần tự kiểm chứng:** Toàn bộ 73 ca test T16, 123 ca test nhóm CYK và 681 ca test toàn dự án đã được chạy thực tế bằng Pytest trên máy cục bộ (0 failed); toàn bộ số liệu biến/luật và thời gian đo R13 được thu thập trực tiếp từ thực thi thật trên `.venv`; thành viên TV2 tự thực hiện đối chiếu JFLAP 7.1, nắm vững mã nguồn kiểm thử và chịu trách nhiệm giải thích khi bảo vệ.
