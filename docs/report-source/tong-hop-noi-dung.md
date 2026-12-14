# T24 – Tổng hợp nội dung báo cáo CFG–CNF–CYK Visualizer

**Người tổng hợp:** Tuấn – TV5. **Ngày:** 14/12/2026. **Nhánh:** `feature/T24-report-source`.

**Commit nguồn:** `e459737e98a81fdeec63182ded35cda5221d2d09`.

Bộ nguồn bàn giao TV4 để biên tập, không phải báo cáo cuối cùng. Tổng hợp 25 tài liệu của 5 TV (24 nhóm task và một kịch bản demo), 8.373 dòng nguồn, 95 liên kết ảnh, 193 liên kết đã chuẩn hóa theo log thu thập. Không thay đổi tài liệu gốc. Các nhận định còn thiếu nguồn hoặc xác nhận được đánh dấu trong [checklist](checklist-noi-dung-minh-chung.md).

**Truy xuất:** [Bản ghép nguyên liệu](tai-lieu-goc.md) · [Task/branch/PR](doi-chieu-task-branch-pr.md) · [Kiểm kê chi tiết](kiem-ke-chi-tiet.md) · [Danh mục REF](danh-muc-tai-lieu-tham-khao.md).

## 1. Giới thiệu và phạm vi

Ứng dụng hỗ trợ nhập văn phạm phi ngữ cảnh (CFG), kiểm tra cú pháp, chuyển sang dạng chuẩn Chomsky (CNF), kiểm tra chuỗi thuộc ngôn ngữ bằng CYK, trực quan hóa bảng quy hoạch động và dựng cây phân tích cú pháp. Hệ thống tách giao diện HTML/CSS/JavaScript, Flask API, service, model và các thuật toán Python. T01 tạo kiến trúc; T21A tích hợp luồng; T21B kiểm chứng triển khai.

Nguồn: [T01 - TV1](tai-lieu-goc.md#source-01), [T10 - TV3](tai-lieu-goc.md#source-10), [T21A - TV4](tai-lieu-goc.md#source-21), [T21B - TV1](tai-lieu-goc.md#source-23). Nguồn kỹ thuật đề xuất cần TV1 xác nhận: [REF05](danh-muc-tai-lieu-tham-khao.md#ref05), [REF06](danh-muc-tai-lieu-tham-khao.md#ref06), [REF10](danh-muc-tai-lieu-tham-khao.md#ref10).

## 2. Cơ sở lý thuyết và thuật ngữ thống nhất

### 2.1. CFG và mô hình dữ liệu

CFG được biểu diễn bởi $G=(V,\Sigma,P,S)$: V là tập biến (ký hiệu không kết thúc), Σ là tập ký hiệu kết thúc, P là tập luật sinh, S là ký hiệu bắt đầu. $V\cap\Sigma=\varnothing$. Mỗi luật có dạng $A\to\alpha$, với A thuộc V, α thuộc $(V\cup\Sigma)^*$. Chuỗi rỗng ε khác với ngôn ngữ rỗng ∅.

Ví dụ: `S -> AB | id`, `A -> a`, `B -> num | ε`. Có 3 biến, 3 terminal và 5 luật sinh. Mô hình `Grammar` dùng `set[str]` cho biến/terminal, `dict[str, set[tuple[str, ...]]]` cho luật sinh và `start_symbol: str`; ε là `()`, khi serialize thành JSON là `[]`.

Nguồn: [T02 - TV5](tai-lieu-goc.md#source-02) §3–4, [T03 - TV5](tai-lieu-goc.md#source-03) §4. Nguồn lý thuyết phù hợp để gắn sau khi TV5 xác nhận: [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03).

### 2.2. CNF và quy ước áp dụng

Luật hợp lệ có dạng A → BC hoặc A → a. Ngoại lệ S → ε chỉ khi ε thuộc ngôn ngữ và S không xuất hiện ở vế phải. Theo quy ước Hopcroft mà T04/T09 chọn, chỉ tạo start mới khi S nullable và xuất hiện ở RHS. Không áp điều kiện Sipser chặt (cấm start ở RHS trong mọi trường hợp) lên kết quả của dự án. Trường hợp S không sinh được terminal được biểu diễn bằng Grammar giữ S nhưng không có luật sinh; không thêm ε.

Nguồn: [T04 - TV2](tai-lieu-goc.md#source-04) §3, [T09 - TV2](tai-lieu-goc.md#source-09) §3, [T07 - TV5](tai-lieu-goc.md#source-07) §3; [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03).

### 2.3. Quy ước thuật ngữ và chỉ số

| Thuật ngữ | Dùng trong báo cáo |
|---|---|
| CFG / CNF | Văn phạm phi ngữ cảnh / dạng chuẩn Chomsky |
| Variable / terminal | Biến / ký hiệu kết thúc |
| Production / start symbol | Luật sinh / ký hiệu bắt đầu |
| Nullable | Biến sinh được ε |
| Unit production / unit-closure | Luật sinh đơn vị / bao đóng đơn vị |
| Generating / non-generating | Sinh được / không sinh được chuỗi terminal (kể cả ε) |
| Reachable / unreachable | Tiếp cận được / không tiếp cận được |
| Useless symbol / binarization | Ký hiệu vô ích / nhị phân hóa |
| CYK | Thuật toán Cocke–Younger–Kasami |
| Trace / backpointer | Dữ liệu truy vết / con trỏ truy vết |
| Parse tree / terminal yield | Cây phân tích cú pháp / dãy lá terminal |
| Membership / accepted / rejected | Kiểm tra thuộc ngôn ngữ / chấp nhận / từ chối |
| Determinism / immutability / mutation | Tính xác định / tính bất biến / thay đổi tại chỗ |
| Test matrix / runner / regression | Ma trận kiểm thử / bộ điều phối kiểm thử / kiểm thử hồi quy |

Backend dùng `(start, length)` với start từ 0. Theo slide, đoạn `[i,j]` hai đầu mút từ 1: `i = start + 1`, `j = start + length`, điểm cắt `k = i + split - 1`. `split` là độ dài đoạn trái. Không trộn quy ước chỉ số trong cùng công thức. Giữ nguyên tên hàm, trường JSON, mã lỗi và endpoint. Nguồn: [T13 - TV1](tai-lieu-goc.md#source-13), [T14 - TV1](tai-lieu-goc.md#source-14), [T18 - TV4](tai-lieu-goc.md#source-18) §4, [T19 - TV4](tai-lieu-goc.md#source-19) §4, [T20 - TV4](tai-lieu-goc.md#source-20) §3; [REF03](danh-muc-tai-lieu-tham-khao.md#ref03).

## 3. Parser, tokenizer và diagnostics (TV5)

Đầu vào: văn bản CFG và ký hiệu bắt đầu tùy chọn. Đầu ra `ParseResult` gồm `success`, `grammar`, `errors`. T02 xây dựng Grammar/Tokenizer/Parser; T03 bổ sung Normalizer, ánh xạ cột gốc và Diagnostics. Các biến được kiểm tra sau khi đọc hết các dòng; nếu có lỗi thì không chuyển Grammar chưa hợp lệ xuống pipeline.

Luồng: kiểm tra kiểu/rỗng → chuẩn hóa dòng và ký hiệu Unicode → tokenize → kiểm tra luật sinh → xây dựng Grammar → kiểm tra biến tham chiếu/start → trả kết quả hoặc lỗi. Quy ước nhận diện `id`, `num` trước terminal một ký tự; lưu dòng/cột từ 1. Không tự động sửa cú pháp. T03 nêu rõ quy tắc biến chưa khai báo là ràng buộc đầu vào của dự án, không phải định nghĩa chung của mọi CFG.

Mã nguồn: `app/models/grammar.py`, `app/services/tokenizer.py`, `normalizer.py`, `parser.py`, `diagnostics.py`. Ví dụ `S → a@b` có lỗi `INVALID_SYMBOL` tại dòng 1 cột 6. Bộ 11 mã lỗi xem T03 §7.1. Thời gian phân tích T03 ước tính O(n+t+r+e log e), bộ nhớ O(n+t+e), với n ký tự, t token, r tham chiếu, e lỗi; chưa tính chi phí chi tiết hash/serialize. T02 có 46 test, T03 có 60 test riêng tại mốc triển khai.

Nguồn: [T02 - TV5](tai-lieu-goc.md#source-02) §4–13, [T03 - TV5](tai-lieu-goc.md#source-03) §5–15, [T05 - TV2](tai-lieu-goc.md#source-05) §4–6; [REF07](danh-muc-tai-lieu-tham-khao.md#ref07), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08). Nguồn lý thuyết T02 chưa được ghi trong file gốc.

## 4. Pipeline CFG → CNF

Đầu vào Grammar hợp lệ; đầu ra Grammar CNF và log/vi phạm. Thứ tự thống nhất: loại ε → loại luật đơn vị → loại ký hiệu vô ích → thay terminal trong RHS dài → nhị phân hóa → kiểm chứng CNF. Không lặp lại định nghĩa CFG ở từng bước. Các thuật toán trả dữ liệu mới, trace ghi lại biến đổi.

| Task | Thuật toán và kết quả | Nguồn |
|---|---|---|
| T04 – TV2 | Lặp điểm cố định tìm nullable; tạo start mới khi cần; sinh tổ hợp bỏ các vị trí nullable; giữ ε hợp lệ. `RemoveEpsilonResult`. | [T04 - TV2](tai-lieu-goc.md#source-04) §3–10 |
| T06 – TV3 | Dựng đồ thị unit; BFS tính bao đóng cho từng biến, sao chép luật không đơn vị từ các biến trong bao đóng; xử lý chu trình. `RemoveUnitResult`. | [T06 - TV3](tai-lieu-goc.md#source-06) §3–7 |
| T07 – TV5 | Lặp tìm generating, loại non-generating, rồi BFS reachable trên grammar trung gian; giữ S nếu ngôn ngữ rỗng. `RemoveUselessResult`. | [T07 - TV5](tai-lieu-goc.md#source-07) §2–8 |
| T08 – TV3 | Thay terminal trong RHS dài bằng biến phụ tái sử dụng; chia luật độ dài k thành k−1 luật nhị phân, k−2 biến phụ; tránh trùng tên. | [T08 - TV3](tai-lieu-goc.md#source-08) §3–5 |
| T09 – TV2 | `validateCNF` kiểm tra cấu trúc, 9 mã vi phạm, ngoại lệ ε, ký hiệu không khai báo và xung đột tập ký hiệu; không biến đổi grammar. | [T09 - TV2](tai-lieu-goc.md#source-09) §3–7 |
| T12 – TV2 | `run_cnf_pipeline_with_trace` adapter chuẩn hóa log, snapshot trước/sau, số luật, luật thêm/xóa, cảnh báo và vi phạm. | [T12 - TV2](tai-lieu-goc.md#source-12) §3–6 |

Các nguồn lý thuyết đã ghi cho T04/T07/T09: [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03). T06/T08 cần chủ phần xác nhận nguồn.

### 4.1. Ví dụ và thuật toán chi tiết

Các đoạn dưới giữ công thức, ví dụ và dữ liệu từ tài liệu gốc. Phần diễn giải trùng đã tập trung ở §2 và bảng pipeline; TV4 có thể chọn đoạn cần thiết thay vì chép toàn bộ.

#### Nguồn chi tiết T04 - TV2

Đối chiếu [T04 - TV2](tai-lieu-goc.md#source-04). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 4. Mô hình dữ liệu và Input/Output

###### 4.1. Input và Output

- **Input:** `grammar: Grammar` định nghĩa tại `app/models/grammar.py` với 4 thành phần `variables: set[str]`, `terminals: set[str]`, `productions: dict[str, set[tuple[str, ...]]]`, `start_symbol: str` và hằng số `EPSILON = ()`.
- **Output:** Đối tượng `RemoveEpsilonResult`:

| Thành phần | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `grammar` | `Grammar` | Văn phạm mới sau khi loại bỏ $\varepsilon$-production (độc lập với input) |
| `nullable_variables` | `set[str]` | Tập tất cả biến $A$ thỏa $A \Rightarrow^* \varepsilon$ |
| `log` | `EpsilonStepLog` | Nhật ký chi tiết phục vụ hiển thị, chẩn đoán (T12) và kiểm thử |

###### 4.2. Cấu trúc log (`EpsilonStepLog` và `RuleChange`)

| Trường của `EpsilonStepLog` | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `step` | `str` | Định danh bước (`"remove_epsilon"`) |
| `nullable_variables` | `list[str]` | Danh sách biến nullable đã sắp xếp |
| `nullable_iterations` | `list[list[str]]` | Biến nullable mới phát hiện ở từng vòng lặp điểm cố định |
| `fresh_start_created` | `bool` | Có tạo ký hiệu bắt đầu mới hay không |
| `old_start_symbol` | `str` | Ký hiệu bắt đầu trước chuyển đổi |
| `new_start_symbol` | `str` | Ký hiệu bắt đầu sau chuyển đổi (`S0`, `S1`, ... hoặc giữ nguyên) |
| `fresh_start_reason` | `str \| None` | Lý do tạo ký hiệu bắt đầu mới |
| `preserves_epsilon` | `bool` | `True` khi giữ `S_new -> ε` (`S0 -> ε` hoặc `S -> ε`) vì $\varepsilon \in L(G)$ |
| `rule_count_before` / `rule_count_after` | `int` | Tổng số luật sinh trước và sau bước chuyển đổi |
| `added_rules` / `removed_rules` | `list[RuleChange]` | Danh sách luật thêm/xóa kèm lý do chi tiết |
| `warnings` | `list[str]` | Cảnh báo biên (grammar rỗng, biến hết luật sinh sau khi bỏ $\varepsilon$, ...) |

Cả `RemoveEpsilonResult`, `EpsilonStepLog` và `RuleChange` đều có phương thức `to_dict()` trả về dữ liệu tương thích JSON và được sắp xếp nhất quán (*deterministic*).

---

##### 5. Thiết kế thuật toán và Pseudocode

###### 5.1. Thuật toán 1 — Tìm tập biến Nullable (`find_nullable_variables`)

```text
ALGORITHM FindNullableVariables(G = (V, Σ, P, S)):
    nullable ← ∅
    iterations ← []

    LOOP:
        newly_nullable ← ∅
        FOR each A ∈ sorted(keys(P)):
            IF A ∈ nullable:
                CONTINUE
            FOR each rhs ∈ P[A]:
                // Với rhs = () (tức ε), điều kiện ∀ X ∈ rhs đúng tầm thường
                IF ∀ X ∈ rhs: X ∈ nullable:
                    newly_nullable ← newly_nullable ∪ {A}
                    BREAK

        IF newly_nullable = ∅:
            BREAK

        nullable ← nullable ∪ newly_nullable
        APPEND sorted(newly_nullable) TO iterations

    RETURN (nullable, iterations)
```

> **Ghi chú cài đặt:** Việc gom `newly_nullable` theo từng lượt đồng bộ (cập nhật `nullable` sau khi duyệt hết toàn bộ biến trong lượt) đảm bảo `nullable_iterations` luôn xác định (*deterministic*), không phụ thuộc thứ tự hash của `dict`/`set` trong Python.

###### 5.2. Thuật toán 2 — Sinh ký hiệu bắt đầu mới (`generate_fresh_start_symbol` / `addFreshStart`)

```text
ALGORITHM GenerateFreshStartSymbol(existing_symbols, base = "S"):
    index ← 0
    WHILE TRUE:
        candidate ← base + str(index)      // S0, S1, S2, ...
        IF candidate ∉ existing_symbols:
            RETURN candidate
        index ← index + 1
```

Tên sinh ra (`S0`, `S1`, `S2`, ...) luôn khớp tuyệt đối với quy ước biểu thức chính quy biến `[A-Z][0-9]*'*` trong `app/services/tokenizer.py`.

###### 5.3. Thuật toán 3 — Loại bỏ luật sinh ε (`removeEpsilon`)

```text
ALGORITHM RemoveEpsilon(G = (V, Σ, P, S)):
    IF |P| = 0:
        RETURN (copy(G), ∅, log_with_warning("Văn phạm rỗng"))

    (nullable, iterations) ← FindNullableVariables(G)

    start_is_nullable ← (S ∈ nullable)
    start_on_rhs ← (∃ (A → α) ∈ P sao cho S ∈ α)
    need_fresh_start ← start_is_nullable AND start_on_rhs
    keep_start_eps ← start_is_nullable AND (NOT need_fresh_start) AND (S → ε ∈ P)

    IF need_fresh_start:
        S_new ← GenerateFreshStartSymbol(V ∪ Σ)
    ELSE:
        S_new ← S

    G' ← Grammar(V' = copy(V), Σ' = copy(Σ), P' = ∅, start = S_new)
    IF need_fresh_start:
        V' ← V' ∪ {S_new}

    FOR each A ∈ sorted(keys(P)):
        FOR each rhs ∈ sorted(P[A]):
            IF rhs = ε:
                IF A = S AND keep_start_eps:
                    ADD (S → ε) TO P'
                    CONTINUE
                LOG removed (A → ε)
                CONTINUE

            ADD (A → rhs) TO P'
            nullable_positions ← [i | 0 ≤ i < |rhs| và rhs[i] ∈ nullable]
            k ← |nullable_positions|

            FOR mask FROM 1 TO (2^k - 1):
                omitted ← { nullable_positions[b] | bit b của mask = 1 }
                variant ← (rhs[i] | 0 ≤ i < |rhs| và i ∉ omitted)
                IF variant = ε:
                    CONTINUE
                ADD (A → variant) TO P'        // set tự động loại luật trùng
                IF variant ∉ P[A] và (A, variant) chưa log:
                    LOG added (A → variant) kèm tên biến đã bỏ

    IF need_fresh_start:
        ADD (S_new → S) TO P'
        LOG added (S_new → S)
    IF start_is_nullable AND NOT keep_start_eps:
        ADD (S_new → ε) TO P'
        LOG added (S_new → ε)

    RETURN RemoveEpsilonResult(G', nullable, log)
```

---

##### 7. Phân tích độ phức tạp

Gọi $|V|$ là số biến, $|P|$ là tổng số luật sinh, $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải của văn phạm, và $k = \max_{(A \to \alpha) \in P} |\{i \mid \alpha_i \in N\}|$ là số lần xuất hiện biến nullable tối đa trên một vế phải.

| Thành phần | Độ phức tạp thời gian | Độ phức tạp bộ nhớ | Giải thích |
|---|---|---|---|
| `find_nullable_variables` | $O(|V| \cdot (|P| + L))$ | $O(|V|)$ | Tối đa $|V| + 1$ vòng lặp, mỗi vòng duyệt qua các luật sinh và kiểm tra ký hiệu vế phải |
| Kiểm tra `S` ở RHS & `generate_fresh_start_symbol` | $O(L + |V| + |\Sigma|)$ | $O(|V| + |\Sigma|)$ | Quét một lượt các vế phải và tìm chỉ số trống |
| Sinh biến thể tổ hợp & loại trùng | $O\left(\sum_{p \in P} |\alpha_p| \cdot 2^{k_p}\right) = O(|P| \cdot m \cdot 2^k)$ | $O(|P| \cdot 2^k)$ | Với mỗi luật có $k_p$ biến nullable ở vế phải, sinh tối đa $2^{k_p} - 1$ biến thể (với $m = \max |\alpha_p|$) |
| Sắp xếp log (deterministic) | $O(|P'| \log |P'|)$ | $O(|P'|)$ | Với $|P'|$ là số luật sau chuyển đổi |
| **Tổng cộng** | **$O(|V| \cdot L + |P| \cdot m \cdot 2^k)$** | **$O(|V| + |\Sigma| + |P| \cdot 2^k)$** | **Trường hợp xấu nhất phụ thuộc lũy thừa $2^k$ theo số biến nullable trên cùng một vế phải** |

> **Nhận xét về giới hạn lý thuyết:** Khi một luật sinh có rất nhiều biến nullable đứng cùng vế phải (ví dụ $S \to A_1 A_2 \dots A_k$ với $k$ lớn), số luật sinh mới có thể tăng theo hàm mũ $2^k - 1$. Trong thực tế với các văn phạm chuẩn và bài toán dạy học, $k$ thường nhỏ ($k \le 5$), nhưng đây là bản chất toán học của bước loại bỏ $\varepsilon$-production cần lưu ý khi phân tích hiệu năng (T23).

---

##### 8. Ví dụ Input và Output thực tế

Xét **Thí dụ 5.10** trong tài liệu môn học [3]:

###### Input

```text
S -> AB
A -> aA | ε
B -> bB | ε
```

###### Quá trình thực hiện

1. **Tìm tập `nullable`:**
   - Vòng 1: `A -> ε`, `B -> ε` $\implies$ `newly_nullable = ["A", "B"]`.
   - Vòng 2: `S -> AB` (cả `A`, `B` đều nullable) $\implies$ `newly_nullable = ["S"]`.
   - Vòng 3: Không thêm biến mới $\implies$ dừng. Kết quả `nullable = {"A", "B", "S"}`.
2. **Kiểm tra điều kiện sinh `S0` (chuẩn Hopcroft):** `S ∈ nullable` nhưng `S` **không** xuất hiện ở vế phải luật nào $\implies$ không cần tạo `S0`, giữ nguyên ký hiệu bắt đầu `S` và bổ sung trực tiếp `S -> ε`.
3. **Sinh biến thể và loại luật $\varepsilon$:**
   - `S -> AB` $\implies$ `S -> AB | A | B | ε`.
   - `A -> aA | ε` $\implies$ `A -> aA | a` (xóa `A -> ε`).
   - `B -> bB | ε` $\implies$ `B -> bB | b` (xóa `B -> ε`).

###### Output JSON thực tế từ `removeEpsilon(grammar).to_dict()`

```json
{
  "grammar": {
    "variables": ["A", "B", "S"],
    "terminals": ["a", "b"],
    "productions": {
      "A": [["a"], ["a", "A"]],
      "B": [["b"], ["b", "B"]],
      "S": [[], ["A"], ["A", "B"], ["B"]]
    },
    "start_symbol": "S"
  },
  "nullable_variables": ["A", "B", "S"],
  "log": {
    "step": "remove_epsilon",
    "nullable_variables": ["A", "B", "S"],
    "nullable_iterations": [["A", "B"], ["S"]],
    "fresh_start_created": false,
    "old_start_symbol": "S",
    "new_start_symbol": "S",
    "fresh_start_reason": null,
    "preserves_epsilon": true,
    "rule_count_before": 5,
    "rule_count_after": 8,
    "added_rules": [
      { "action": "added", "lhs": "A", "rhs": ["a"], "rule": "A -> a", "reason": "Sinh từ A -> a A khi loại bỏ biến nullable (A)." },
      { "action": "added", "lhs": "B", "rhs": ["b"], "rule": "B -> b", "reason": "Sinh từ B -> b B khi loại bỏ biến nullable (B)." },
      { "action": "added", "lhs": "S", "rhs": [], "rule": "S -> ε", "reason": "Thêm S -> ε để bảo toàn chuỗi rỗng ε ∈ L(G) (không cần tạo biến bắt đầu mới vì S không xuất hiện ở vế phải)." },
      { "action": "added", "lhs": "S", "rhs": ["A"], "rule": "S -> A", "reason": "Sinh từ S -> A B khi loại bỏ biến nullable (B)." },
      { "action": "added", "lhs": "S", "rhs": ["B"], "rule": "S -> B", "reason": "Sinh từ S -> A B khi loại bỏ biến nullable (A)." }
    ],
    "removed_rules": [
      { "action": "removed", "lhs": "A", "rhs": [], "rule": "A -> ε", "reason": "Loại bỏ luật sinh ε: A -> ε" },
      { "action": "removed", "lhs": "B", "rhs": [], "rule": "B -> ε", "reason": "Loại bỏ luật sinh ε: B -> ε" }
    ],
    "warnings": []
  }
}
```

---

#### Nguồn chi tiết T06 - TV3

Đối chiếu [T06 - TV3](tai-lieu-goc.md#source-06). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 4. Thiết kế giải thuật & Cấu trúc dữ liệu

###### 4.1. Cấu trúc dữ liệu

- **Đồ thị đơn vị (`unit_graph`):** Biểu diễn dưới dạng danh sách kề `dict[str, set[str]]`, trong đó `unit_graph[A]` lưu tập hợp tất cả biến $B$ sao cho có luật $A \to B$.
- **Bao đóng đơn vị (`closures`):** `dict[str, set[str]]`, ánh xạ mỗi biến $A$ tới tập hợp $\text{UNIT}(A)$.
- **Bản ghi log (`log_data`):**
  - `original_unit_count`: Số lượng luật đơn vị ban đầu.
  - `original_unit_rules`: Danh sách các cặp $(A, B)$ của luật đơn vị gốc.
  - `unit_graph`: Danh sách kề biểu diễn đồ thị.
  - `unit_closures`: Bao đóng đơn vị của từng biến.
  - `cycles`: Danh sách các chu trình đơn vị phát hiện được.
  - `added_productions`: Danh sách các luật mới được kế thừa cho từng biến.
  - `steps`: Nhật ký các bước xử lý từng bước dạng văn bản.
  - `initial_production_count`, `final_production_count`: Thống kê trước và sau.

###### 4.2. Luồng thuật toán (Pseudocode)

```text
Algorithm remove_unit_productions(Grammar G):
    Input: Văn phạm CFG G = (V, Σ, P, S)
    Output: Văn phạm G' không chứa unit productions và log thực thi

    1. Khởi tạo G_unit = (V, E) với E = {}
    2. Với mỗi (A -> rhs) trong P:
           Nếu len(rhs) == 1 và rhs[0] thuộc V:
               Thêm cạnh (A, rhs[0]) vào G_unit

    3. Với mỗi biến A thuộc V:
           UNIT[A] = {A}
           Queue Q = [A]
           Trong khi Q không rỗng:
               curr = Q.dequeue()
               Với mỗi B thuộc G_unit[curr]:
                   Nếu B chưa có trong UNIT[A]:
                       Thêm B vào UNIT[A]
                       Q.enqueue(B)

    4. Khởi tạo P' = {v: {} với mọi v thuộc V}
    5. Với mỗi A thuộc V:
           Với mỗi B thuộc UNIT[A]:
               Với mỗi (B -> alpha) trong P:
                   Nếu NOT (len(alpha) == 1 và alpha[0] thuộc V):
                       Thêm (A -> alpha) vào P'[A]

    6. G'.productions = P'
    7. Trả về (G', log)
```

---

##### 5. Cài đặt chi tiết (Code Walkthrough)

Toàn bộ thuật toán được đóng gói tại file:
[`app/algorithms/cnf/remove_unit.py`](../../app/algorithms/cnf/remove_unit.py)

###### 5.1. Nhận diện luật đơn vị

```python
def is_unit_production(rhs: Production, variables: set[str]) -> bool:
    return len(rhs) == 1 and rhs[0] in variables
```
Hàm kiểm tra điều kiện cần và đủ: vế phải có đúng 1 ký hiệu và ký hiệu đó nằm trong tập biến `variables`.

###### 5.2. Tính toán Unit-Closure bằng BFS

```python
def compute_unit_closures(grammar: Grammar) -> dict[str, set[str]]:
    graph = build_unit_graph(grammar)
    closures: dict[str, set[str]] = {}

    for var in sorted(grammar.variables):
        closure: set[str] = {var}
        queue: deque[str] = deque([var])

        while queue:
            current = queue.popleft()
            for neighbor in graph.get(current, set()):
                if neighbor not in closure:
                    closure.add(neighbor)
                    queue.append(neighbor)

        closures[var] = closure

    return closures
```
- Khởi tạo `closure = {var}` đảm bảo tính phản xạ.
- Duyệt theo BFS qua hàng đợi `deque` đảm bảo thăm mọi biến liên thông một cách có thứ tự và tránh lặp vô tận khi gặp chu trình.

###### 5.3. Xử lý chu trình và tái tạo luật sinh

```python
for var in sorted(grammar.variables):
    unit_closure = closures.get(var, {var})
    for target_var in sorted(unit_closure):
        for rhs in grammar.get_productions(target_var):
            if not is_unit_production(rhs, grammar.variables):
                if rhs not in new_grammar.get_productions(var):
                    new_grammar.add_production(var, rhs)
```
- Sử dụng tập hợp `set[Production]` để tự động loại bỏ các luật sinh trùng lặp khi gom luật từ chu trình hoặc đồ thị nhánh (diamond).
- Toàn bộ luật đơn vị cũ không được đưa vào `new_grammar`, qua đó triệt tiêu sạch 100% luật đơn vị.

---

##### 6. Phân tích độ phức tạp thuật toán

Cho:
- $|V|$: Số lượng biến (non-terminals) trong văn phạm.
- $|P|$: Tổng số lượng luật sinh ban đầu.
- $|\Sigma|$: Số lượng ký hiệu kết thúc (terminals).
- $E_{unit} \le |V|^2$: Số lượng luật đơn vị (cung trên đồ thị đơn vị).

###### 6.1. Độ phức tạp thời gian (Time Complexity)

1. **Xây dựng đồ thị đơn vị (`build_unit_graph`):**
   - Duyệt qua từng luật sinh trong $P$: $O(|P|)$.
2. **Tính bao đóng đơn vị (`compute_unit_closures`):**
   - Với mỗi biến $A \in V$ (tổng cộng $|V|$ biến), ta chạy BFS trên đồ thị đơn vị có tối đa $|V|$ đỉnh và $|E_{unit}|$ cạnh.
   - Chi phí mỗi lần BFS: $O(|V| + |E_{unit}|)$.
   - Tổng chi phí tính bao đóng: $O(|V| \cdot (|V| + |E_{unit}|))$.
   - Trong trường hợp xấu nhất ($|E_{unit}| = O(|V|^2)$), thời gian là $O(|V|^3)$. Với văn phạm thực tế, $|E_{unit}| \ll |V|^2$, chi phí gần với $O(|V|^2)$.
3. **Phát hiện chu trình (`detect_unit_cycles`):**
   - Chạy DFS trên đồ thị đơn vị: $O(|V| + |E_{unit}|)$.
4. **Tái tạo tập luật sinh không đơn vị:**
   - Với mỗi biến $A \in V$, duyệt qua từng biến $B \in \text{UNIT}(A)$ ($|\text{UNIT}(A)| \le |V|$), và với mỗi $B$ duyệt qua các luật sinh của $B$: $O(|V| \cdot |P|)$.

**Tổng độ phức tạp thời gian:**
$$\mathcal{O}(|P| + |V| \cdot (|V| + |E_{unit}|) + |V| \cdot |P|) = \mathcal{O}(|V|^3 + |V| \cdot |P|)$$
Với các grammar nhỏ trong bộ test hiện tại, thời gian xử lý là rất nhỏ; việc đánh giá định lượng sẽ được thực hiện ở T23.

###### 6.2. Độ phức tạp không gian (Space Complexity)

- Đồ thị đơn vị: $O(|V| + |E_{unit}|)$.
- Bảng bao đóng `closures`: lưu tối đa $|V| \times |V|$ phần tử $\implies O(|V|^2)$.
- Hàng đợi BFS: tối đa $|V|$ phần tử $\implies O(|V|)$.
- Văn phạm mới $G'$: chứa tối đa $|V| \times |P|$ luật sinh $\implies O(|V| \cdot |P|)$.

**Tổng độ phức tạp không gian:**
$$\mathcal{O}(|V|^2 + |V| \cdot |P|)$$

---

#### Nguồn chi tiết T07 - TV5

Đối chiếu [T07 - TV5](tai-lieu-goc.md#source-07). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 3. Thiết kế và thuật toán

~~~mermaid
flowchart TD
    A[Grammar Input] --> B[Find Generating Variables]
    B --> C[Remove Non-generating]
    C --> D[Intermediate Grammar]
    D --> E[Find Reachable Symbols]
    E --> F[Remove Unreachable]
    F --> G[Output Grammar and Log]
~~~

| Thành phần | Chức năng |
|---|---|
| find_generating_variables() | Tìm generating bằng lặp điểm cố định |
| remove_non_generating() | Loại biến non-generating và luật liên quan |
| find_reachable_symbols() | Tìm biến và terminal reachable bằng BFS |
| remove_unreachable() | Loại ký hiệu unreachable |
| removeUseless() | Điều phối hai giai đoạn xử lý |
| remove_useless_symbols() | Alias của removeUseless() |
| UselessRuleChange | Ghi nhận luật sinh bị loại và lý do |
| UselessStepLog | Lưu log chi tiết quá trình biến đổi |
| RemoveUselessResult | Chứa Grammar kết quả và log |

**Giai đoạn 1 - Non-generating:** Khởi tạo Generating = ∅. Duyệt các luật A → α, nếu mọi ký hiệu trong α thuộc Σ ∪ Generating thì thêm A vào tập generating mới. Lặp đến khi tập generating không thay đổi. Loại các biến không generating và mọi luật sinh liên quan. Epsilon được biểu diễn bằng tuple rỗng nên cũng thỏa điều kiện generating.

**Giai đoạn 2 - Unreachable:** Khởi tạo ReachableVariables = {S}, ReachableTerminals = ∅ và hàng đợi chứa S. Dùng BFS duyệt các luật sinh trên Grammar trung gian, ghi nhận terminal và đưa các biến chưa thăm vào hàng đợi. Sau khi duyệt xong, loại các ký hiệu và luật sinh không reachable.

~~~text
Input: Grammar G
Output: RemoveUselessResult

1. Tìm generating variables bằng lặp điểm cố định.
2. Loại non-generating để tạo Grammar G1.
3. Tìm reachable symbols trên G1 bằng BFS.
4. Loại unreachable để tạo Grammar G2.
5. Cập nhật V, Σ, P và giữ nguyên start symbol.
6. Ghi nhận luật sinh, ký hiệu bị loại và log biến đổi.
7. Trả về Grammar G2 cùng log.
~~~

Nếu S không generating, ngôn ngữ là tập rỗng. Thuật toán giữ V = {S}, Σ = ∅ và P = ∅ để bảo toàn cấu trúc Grammar. Không thêm S → ε vì L(G) = ∅ khác với L(G) = {ε}.

##### 4. Ví dụ minh họa

~~~text
S -> AB | a
A -> b
B -> B
C -> c
~~~

| Giai đoạn | Kết quả |
|---|---|
| Generating | {S, A, C} |
| Non-generating | {B} |
| Luật bị loại ở giai đoạn 1 | S → AB, B → B |
| Grammar trung gian | S → a; A → b; C → c |
| Reachable | {S, a} |
| Unreachable | {A, C, b, c} |
| Luật bị loại ở giai đoạn 2 | A → b, C → c |
| Grammar cuối cùng | S → a |

| Thành phần | Ban đầu | Sau generating | Sau reachable |
|---|---|---|---|
| V | {S, A, B, C} | {S, A, C} | {S} |
| Σ | {a, b, c} | {a, b, c} | {a} |
| Số luật sinh | 5 | 3 | 1 |

Kết quả loại 3 biến, 2 terminal và 4 luật sinh, đồng thời bảo toàn L(G) = L(G') = {a}.

##### 5. Tính đúng đắn và độ phức tạp

Gọi G1 là văn phạm sau khi loại non-generating, G2 là văn phạm sau khi loại unreachable. Mọi quá trình suy dẫn thành công từ S đến chuỗi terminal chỉ có thể sử dụng biến generating, do đó loại non-generating không làm mất chuỗi thuộc L(G). Tương tự, các ký hiệu unreachable không xuất hiện trong bất kỳ quá trình suy dẫn nào từ S nên việc loại chúng không làm thay đổi ngôn ngữ. Hai giai đoạn chỉ loại luật sinh, không tạo luật mới. Suy ra L(G) = L(G1) = L(G2).

Quy ước n = |V|, t = |Σ|, p = |P|, m là tổng số ký hiệu ở vế phải các luật sinh.

| Giai đoạn | Thời gian xử lý cốt lõi |
|---|---|
| Tìm generating | O((n+1)(n+t+p+m)) |
| Loại non-generating | O(n+t+p+m) |
| Tìm reachable bằng BFS | O(n+p+m) |
| Loại unreachable | O(n+t+p+m) |

Mỗi vòng generating bổ sung ít nhất một biến hoặc kết thúc nên có tối đa n vòng bổ sung. BFS đưa mỗi biến vào hàng đợi tối đa một lần. Độ phức tạp bộ nhớ bổ sung là O(n+t+p+m). Phân tích giả định tra cứu set/dictionary có chi phí trung bình O(1), chưa tính đầy đủ chi phí sắp xếp phục vụ determinism và sao chép dữ liệu log.

#### Nguồn chi tiết T08 - TV3

Đối chiếu [T08 - TV3](tai-lieu-goc.md#source-08). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 3. Cơ sở lý thuyết & Ví dụ minh họa

###### 3.1. Định nghĩa Dạng chuẩn Chomsky (CNF)

Một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ ở dạng chuẩn Chomsky nếu mọi luật sinh trong $P$ đều thuộc một trong các dạng:
- $A \to BC$ với $A, B, C \in V$ (vế phải gồm đúng 2 biến)
- $A \to a$ với $A \in V, a \in \Sigma$ (vế phải gồm đúng 1 terminal)
- $S \to \varepsilon$ (chỉ cho phép ở ký hiệu bắt đầu $S$ nếu $\varepsilon \in L(G)$)

###### 3.2. Ví dụ minh họa từng bước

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

##### 4. Thiết kế giải thuật & Độ phức tạp

Toàn bộ thuật toán được cài đặt tại [`app/algorithms/cnf/binarize.py`](../../app/algorithms/cnf/binarize.py) và export tại [`app/algorithms/cnf/__init__.py`](../../app/algorithms/cnf/__init__.py).

###### 4.1. Đảm bảo tên biến trung gian duy nhất

- Khởi tạo tập `used_symbols = set(grammar.variables) | set(grammar.terminals)`.
- Với `replaceTerminals`: tạo tên gợi nhớ `T_<UPPER>` (hoặc `T_SYM` nếu là ký tự đặc biệt). Nếu tên đã nằm trong `used_symbols` (ví dụ `T_A` đã tồn tại từ trước), tự động tăng hậu tố `T_A_1`, `T_A_2`, ... cho đến khi duy nhất.
- Với `binarize`: dùng bộ đếm sinh `B1`, `B2`, ..., bỏ qua mọi tên đã có trong `used_symbols`.

###### 4.2. Độ phức tạp thuật toán

Gọi $|P|$ là số luật sinh ban đầu và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải các luật sinh:
- **`replaceTerminals`**: Duyệt qua từng ký hiệu trong mọi vế phải, tra cứu/tạo biến trong `dict` và `set` mất $O(1)$ $\implies$ **Thời gian $O(L)$**, **Không gian $O(|P| + L)$**.
- **`binarize`**: Với mỗi luật độ dài $k > 2$, tách thành $k - 1$ luật nhị phân và tạo $k - 2$ biến mới $\implies$ **Thời gian $O(L)$**, **Không gian $O(L)$**.

---

#### Nguồn chi tiết T09 - TV2

Đối chiếu [T09 - TV2](tai-lieu-goc.md#source-09). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 4. Bảng mã vi phạm (`CNFViolationCode`)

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

##### 5. Thiết kế giải thuật và Độ phức tạp

###### 5.1. Cấu trúc dữ liệu trả về

Cài đặt tại [validate_cnf.py](../../app/algorithms/cnf/validate_cnf.py), re-export qua [`__init__.py`](../../app/algorithms/cnf/__init__.py):

- `CNFViolationCode(StrEnum)`: 9 mã vi phạm dạng chuỗi, tương thích Python 3.11+.
- `CNFViolation`: `code`, `lhs`, `rhs` (`Production | None`), `message`, `suggestion`, `fix_step`, `to_dict()`.
- `CNFRuleCheck`: `lhs`, `rhs`, `form`, `codes`, property `is_valid`, `to_dict()`.
- `ValidateCNFResult`: `is_cnf`, `violations`, `rule_checks`, `warnings`, `summary`, `to_dict()` (kèm `"step": "validate_cnf"` để tích hợp T12).
- Bất biến của `summary`:
  - `valid_rules == binary_rules + terminal_rules + start_epsilon_rules`
  - `valid_rules + invalid_rules == total_rules`
  - `violation_count == len(violations)` (có thể lớn hơn `invalid_rules` nếu 1 luật có 2 lỗi hoặc có lỗi cấp grammar `INVALID_START_SYMBOL`).

###### 5.2. Pseudocode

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

###### 5.3. Độ phức tạp

Gọi $|P|$ là số luật sinh và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải:
- **Kiểm tra từng luật & tìm `rules_with_start`:** mỗi ký hiệu ở vế phải được duyệt hằng số lần, tra cứu tập hợp `set` trung bình $O(1)$ $\implies$ **$O(L)$**.
- **Sắp xếp để kết quả xác định (`sorted`):** **$O(|P| \log |P|)$** (nhờ vậy output JSON luôn giống nhau giữa các lần chạy).
- **Tổng thời gian:** **$O(|P| \log |P| + L)$**.
- **Không gian phụ:** **$O(|P| + L)$** để lưu `rule_checks`, `violations` và chuỗi định dạng luật.

---

##### 6. Ví dụ Input / Output JSON thực tế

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

#### Nguồn chi tiết T12 - TV2

Đối chiếu [T12 - TV2](tai-lieu-goc.md#source-12). Các mã trích dẫn số trong đoạn gốc là mã cục bộ của task; đối chiếu bảng ánh xạ cuối tài liệu.

##### 3. Thiết kế cấu trúc Log & Diagnostics thống nhất

###### 3.1. Vì sao cần lớp chuẩn hóa ở T12?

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

###### 3.2. Danh sách API công khai

- **6 wrapper từng bước:** `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`.
- **2 hàm chạy toàn pipeline:**
  - `run_cnf_pipeline_with_trace(grammar)` (alias `traceCNFPipeline`): kiểm tra đầu vào `Grammar` (`TypeError` nếu sai kiểu), kiểm tra tiền điều kiện CFG (`_check_cfg_preconditions`: `start_symbol` hợp lệ và $V \cap \Sigma = \emptyset$), chạy lần lượt 5 bước biến đổi + `validateCNF`. Nếu bước biến đổi phát sinh `ValueError` hoặc kiểm chứng cuối thất bại, hàm ghi `status="failed"` và trả đầy đủ `errors` + log các bước trước đó thay vì crash.
  - `convert_cfg_text_to_cnf_with_trace(text, start_symbol=None)`: gọi `parseGrammar` trước; nếu lỗi cú pháp trả ngay `CNFPipelineTrace(success=False, is_cnf=False, steps=[], errors=[...])` kèm đủ số dòng/cột và gợi ý sửa từ T03.

###### 3.3. Đảm bảo bất biến đầu vào (*Immutability*) và tính xác định (*Determinism*)

- Trước khi gọi hàm lõi của từng bước, wrapper chụp snapshot `grammar.to_dict()` và `grammar.production_count()`.
- Mọi hàm lõi T04–T09 và T11 đều tạo `Grammar` mới thay vì sửa trực tiếp `grammar` đầu vào.
- Trong `to_dict()` của `CNFStepDiagnostic` và `CNFPipelineTrace`, các cấu trúc lồng nhau (`input_grammar`, `output_grammar`, `details`, `violations`, `errors`) đều được sao chép sâu (`copy.deepcopy`), đảm bảo bên gọi sửa dữ liệu trả về không làm biến dạng log gốc.
- Toàn bộ `added_rules`, `removed_rules` được sắp theo `(lhs, rhs, action, reason)` nên chạy lặp nhiều lần luôn cho ra JSON giống nhau tuyệt đối.

---

##### 4. Ví dụ Log JSON thực tế

###### 4.1. Văn phạm hợp lệ đi qua đủ 6 bước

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

###### 4.2. Văn phạm lỗi cú pháp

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

##### 6. Hạn chế và hướng tích hợp

1. **Chi phí bộ nhớ lưu snapshot ở mỗi bước:** Mỗi `CNFStepDiagnostic` giữ đầy đủ cả `input_grammar` và `output_grammar` dạng `dict` để đảm bảo tính độc lập khi hiển thị/kiểm tra từng bước. Với văn phạm có nhiều biến nullable liên tiếp gây bùng nổ $O(2^k)$ luật, dung lượng JSON trace tăng theo $O(\text{steps} \times |P|_{\max})$. Có thể tối ưu sau bằng cờ tùy chọn chỉ lưu `output_grammar` (vì `steps[i].input_grammar == steps[i-1].output_grammar`).
2. **Chưa đo thời gian chạy từng bước trong trace:** Module tập trung vào chẩn đoán logic và bất biến dữ liệu (để output JSON luôn xác định tuyệt đối khi chạy test lặp lại). Việc đo thời gian thực thi từng bước và tổng số luật trên bộ test lớn thuộc **T23 (Thực nghiệm)**.
3. **Chưa thay thế `_run_cnf_pipeline` trong `app/routes.py`:** Để giữ phạm vi sạch và tránh xung đột với cấu trúc response tự luận của T10 (TV3), `diagnostics.py` được thiết kế độc lập. Ở bước tích hợp cuối (**T21A**), backend có thể gọi trực tiếp `run_cnf_pipeline_with_trace` để loại bỏ trùng lặp logic gom log trong `routes.py`.
4. **Kiểm tra cấu trúc thủ công ở từng wrapper riêng lẻ:** Khi gọi trực tiếp từng hàm biến đổi đơn lẻ trên `Grammar` dựng tay có ký hiệu chưa khai báo (không đi qua `parseGrammar`), chỉ `replaceTerminals`/`binarize` ném `ValueError`; hàm tổng `run_cnf_pipeline_with_trace` đã bổ sung `_check_cfg_preconditions` cho `start_symbol` và $V \cap \Sigma = \emptyset$ cùng nhánh bắt `ValueError` an toàn.

---

## 5. CYK, trace và cây phân tích

T11 lập chỉ mục terminal → biến và cặp biến → biến cha; T13 tạo bảng tam giác và hàng cơ sở; T14 duyệt length/start/split, tra pair index, điền tập biến và lưu backpointer. Với n>0, chấp nhận khi start thuộc cell(0,n); với n=0, xét luật start → ε hợp lệ. T17 giải thích nguyên nhân chấp nhận/từ chối và thống kê; T18 dựng cây từ kết quả CYK, không tạo thêm bảng backpointer.

Công thức theo backend: `T[start,length]` là hợp các A sao cho A→BC, B thuộc T[start,split] và C thuộc T[start+split,length−split]. Tập cơ sở lấy từ terminal_index. Cây chọn một cách phân tích xác định; văn phạm mơ hồ có thể có nhiều lựa chọn, không khẳng định đã liệt kê mọi cây.

Nguồn: [T11 - TV1](tai-lieu-goc.md#source-11), [T13 - TV1](tai-lieu-goc.md#source-13), [T14 - TV1](tai-lieu-goc.md#source-14), [T17 - TV3](tai-lieu-goc.md#source-17), [T18 - TV4](tai-lieu-goc.md#source-18). Lý thuyết: [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03); nguồn trực tiếp T11/T13/T14/T17 cần xác nhận.

### 5.1. Chi phí lý thuyết và cài đặt

Số ô n(n+1)/2; số điểm chia n(n²−1)/6. CYK quét luật nhị phân có cận O(n³|P|). Cài đặt tra chỉ mục có chi phí duyệt cặp và producer O(n³m²k), m là số biến tối đa trong ô, k là số producer tối đa của một cặp. Không đồng nhất số luật kích hoạt với số cặp được kiểm tra (kể cả cặp không có producer). Bảng chiếm O(n²|V|); trace/backpointer cần bộ nhớ bổ sung. T16/T23 ghi chi phí sắp xếp, copy set và tìm trùng tuyến tính trong danh sách trace. Vì vậy không dùng O(n³) làm cận duy nhất cho toàn bộ implementation hoặc thời gian UI.

Nguồn: [T14 - TV1](tai-lieu-goc.md#source-14) §5, [T16 - TV2](tai-lieu-goc.md#source-16) §6, [T17 - TV3](tai-lieu-goc.md#source-17) §4, [T23 - TV3](tai-lieu-goc.md#source-25) §4–5. Cần TV1/TV2/TV3 thống nhất cách phát biểu cận; không biến nhận xét thực nghiệm thành định lý.

### 5.2. Nội dung triển khai chi tiết

#### T11 - TV1

Nguồn: [T11 - TV1](tai-lieu-goc.md#source-11).

##### 3. Hợp đồng đầu vào và đầu ra

###### Đầu vào

Một đối tượng `Grammar` đã đạt CNF theo `validateCNF` của T09. Các dạng luật
được chấp nhận là:

- `A -> a`.
- `A -> B C`.
- Ngoại lệ `S -> ε` khi thỏa điều kiện CNF.

Grammar sai CNF bị từ chối bằng `ValueError` kèm mã vi phạm. Đầu vào không
phải `Grammar` bị từ chối bằng `TypeError`.

###### Đầu ra

`CNFRuleIndex` chứa:

```python
terminal_index: dict[str, set[str]]
pair_index: dict[tuple[str, str], set[str]]
```

Để tương thích trực tiếp với tên trong bảng phân công, kết quả cũng cung cấp
hai property alias `terminalIndex` và `pairIndex`. Code Python mới vẫn nên ưu
tiên hai tên chuẩn snake_case là `terminal_index` và `pair_index`.

Trong đó:

- `terminal_index[a] = {A | A -> a thuộc P}`.
- `pair_index[(B, C)] = {A | A -> B C thuộc P}`.

Các giá trị dùng `set` để một biến không bị lặp lại. Hàm không thay đổi
`Grammar` đầu vào. Luật `S -> ε` không được đưa vào hai chỉ mục vì nó không
thuộc hai phép tra cứu trên.

##### 5. Pseudocode

```text
BUILD-CNF-INDEX(G):
    validation <- VALIDATE-CNF(G)
    if validation không hợp lệ:
        raise lỗi kèm mã vi phạm

    terminalIndex <- bảng rỗng
    pairIndex <- bảng rỗng

    for mỗi luật A -> rhs trong P:
        if rhs có đúng một terminal a:
            thêm A vào terminalIndex[a]
        else if rhs có đúng hai biến B, C:
            thêm A vào pairIndex[(B, C)]
        else if rhs là epsilon hợp lệ của start:
            bỏ qua

    return terminalIndex, pairIndex
```

##### 6. Độ phức tạp

Gọi `|P|` là số production:

- Riêng thời gian tạo hai chỉ mục: `O(|P|)` vì mỗi luật được duyệt đúng một
  lần và không sắp xếp trong vòng lặp lập chỉ mục.
- Bộ nhớ bổ sung: `O(|P|)` trong trường hợp tổng quát.
- Tra cứu terminal trung bình: `O(1)` bằng bảng băm.
- Tra cứu cặp biến trung bình: `O(1)` bằng bảng băm.

Hàm `buildCNFIndex` gọi `validateCNF` trước khi xây chỉ mục. Vì validator tạo
diagnostics xác định và có các thao tác sắp xếp, nếu tính toàn bộ hàm gồm cả
xác thực thì cận thời gian có thể là `O(|P| log |P|)`. Khẳng định `O(|P|)` ở
trên chỉ áp dụng cho riêng pha lập `terminal_index` và `pair_index` sau khi
grammar đã được xác nhận đạt CNF.

Việc sắp xếp chỉ được thực hiện trong `to_dict()` để tạo output ổn định phục
vụ API, test và JSON; nó không nằm trên đường tra cứu của CYK.

Việc trả một bản sao `set` ở hai hàm tra cứu có chi phí theo số biến trong kết
quả, đồng thời ngăn mã gọi bên ngoài sửa trực tiếp dữ liệu nội bộ của chỉ mục.

#### T13 - TV1

Nguồn: [T13 - TV1](tai-lieu-goc.md#source-13).

##### 2. Nội dung thực hiện

T13 tạo nền tảng để T14 cài đặt ba vòng lặp `length/start/split` của thuật
toán CYK. Phần này chưa kết luận Accepted/Rejected và chưa điền các hàng có
độ dài từ 2 trở lên.

###### Cấu trúc bảng

Bảng được truy cập bằng `cell(start, length)`. Nội bộ,
`rows[length - 1][start]` chứa tập các biến sinh được đoạn token bắt đầu tại
`start` và có độ dài `length`.

Với 5 token, bảng có số ô theo từng hàng là `5, 4, 3, 2, 1`. Hàng đầu tiên
là hàng cơ sở, các hàng còn lại được để rỗng cho T14.

Minh họa tọa độ cho chuỗi `baaba` (`?` là ô T14 chưa điền):

| length | Các ô theo `start` |
| --- | --- |
| 5 | `(0,5) ?` |
| 4 | `(0,4) ?` · `(1,4) ?` |
| 3 | `(0,3) ?` · `(1,3) ?` · `(2,3) ?` |
| 2 | `(0,2) ?` · `(1,2) ?` · `(2,2) ?` · `(3,2) ?` |
| 1 | `(0,1) {B}` · `(1,1) {A,C}` · `(2,1) {A,C}` · `(3,1) {B}` · `(4,1) {A,C}` |

Khởi tạo bảng cần `O(n)` ô cơ sở và `O(n)` lần tra chỉ mục terminal (trung
bình `O(1)` mỗi lần). Việc cấp phát toàn bộ bảng tam giác cần `O(n²)` ô rỗng.

###### Khởi tạo hàng cơ sở

Hàm `initialize_cyk(grammar, tokens)` tái sử dụng `build_cnf_index()` của T11:

1. Xác thực grammar đạt CNF và tạo `terminal_index`.
2. Tạo bảng tam giác rỗng.
3. Với mỗi token ở vị trí `i`, tra `terminal_index[token]`.
4. Thêm toàn bộ biến tìm được vào `cell(i, 1)`.
5. Tạo trace riêng cho từng biến.

Ví dụ với `A -> a`, `C -> a`, token `a` tạo ô `{A, C}` thay vì chỉ giữ một
biến.

###### Trace model

Mỗi `CYKTraceEntry` lưu:

- biến và vế phải của luật;
- vị trí bắt đầu và độ dài đoạn;
- nguồn `terminal` hoặc `binary`;
- token của hàng cơ sở;
- `split`, biến trái và biến phải dành sẵn cho T14.

Quy ước chính thức: `split` là **độ dài đoạn con trái**, thỏa
`1 <= split < length`. Với ô `(start, length)`, hai ô con là
`(start, split)` và `(start + split, length - split)`. Đây không phải chỉ số
cắt tuyệt đối.

Trace được đánh chỉ mục bởi `(start, length, variable)` và giá trị là danh
sách entry để không làm mất nhiều cách sinh trong văn phạm mơ hồ.

##### 3. Trường hợp biên

- Chuỗi rỗng tạo bảng kích thước 0 và trace rỗng.
- Chuỗi độ dài 1 tạo đúng một ô cơ sở.
- Terminal nhiều ký tự như `id` vẫn được xem là một token.
- Terminal không có producer giữ ô rỗng và được ghi theo từng lần gặp vào
  `unknown_tokens`, ví dụ `("x", "x")`. `tokens_not_in_grammar` phân biệt
  token ngoài Σ; `tokens_without_producer` là token thuộc Σ nhưng không có
  luật `A -> terminal`.
- Grammar chưa đạt CNF bị từ chối với mã vi phạm từ T09/T11.
- Grammar và danh sách token đầu vào không bị thay đổi.
- Kết quả có `to_dict()` ổn định và tương thích JSON.

Tầng gọi/API cần dùng
`tokenize_word(word, terminals=grammar.terminals)` trong
`app/services/tokenizer.py` trước khi gọi `initialize_cyk`. Hàm tiện ích
`run_cyk_word` của T14 thực hiện đúng luồng này.

##### 4. API bàn giao cho T14

```python
result = initialize_cyk(grammar, tokens)
result.table.cell(start, length)
result.rule_index.variables_for_pair(left, right)
result.traces_for(start, length, variable)
```

T14 có thể thêm trực tiếp biến vào `table.cell(start, length)` và thêm
`CYKTraceEntry(source="binary", split=..., left_variable=...,
right_variable=...)` vào trace tương ứng.

#### T14 - TV1

Nguồn: [T14 - TV1](tai-lieu-goc.md#source-14).

##### 2. Thuật toán

Sau khi T13 điền hàng cơ sở, T14 duyệt ba vòng:

```text
for length = 2..n:
    for start = 0..n-length:
        for split = 1..length-1:
            left  = cell(start, split)
            right = cell(start + split, length - split)
            for B in left, C in right:
                for A in pairIndex[(B, C)]:
                    add A vào cell(start, length)
                    lưu backpointer A -> B C
```

Quy ước `split` là **độ dài đoạn con trái**, không phải tọa độ tuyệt đối.
Vì vậy luôn có `1 <= split < length`.

Kết luận:

- Chuỗi khác rỗng được chấp nhận khi start symbol thuộc `cell(0, n)`.
- Chuỗi rỗng được chấp nhận khi grammar CNF có luật `S -> ε` hợp lệ.
- Các trường hợp còn lại trả về `Rejected`.

##### 3. Trace và văn phạm mơ hồ

Mỗi binary trace lưu biến, cặp biến vế phải, `start`, `length`, `split` và
hai biến con. Một khóa `(start, length, variable)` giữ danh sách backpointer
nên không làm mất nhiều cách sinh của văn phạm mơ hồ. Khi xuất JSON, entry
được sắp xếp để kết quả xác định 100%.

##### 4. Tokenizer và token không có producer

`run_cyk_word(grammar, word)` gọi:

```python
tokenize_word(word, terminals=grammar.terminals)
```

nhằm hỗ trợ terminal nhiều ký tự như `id`, `num` và toán tử. Kết quả phân
biệt `unknown_tokens`, `tokens_not_in_grammar` và
`tokens_without_producer` để T17 giải thích Rejected chính xác.

#### T17 - TV3

Nguồn: [T17 - TV3](tai-lieu-goc.md#source-17).

##### 3. Thiết kế Module & API Contract (Bàn giao cho TV4 — T19)

###### 3.1. Các file mã nguồn liên quan

- [`app/algorithms/cyk/explanation.py`](../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- [`app/algorithms/cyk/__init__.py`](../../app/algorithms/cyk/__init__.py): Export toàn bộ hàm & dataclass của T17.
- [`app/routes.py`](../../app/routes.py): Nối `run_cyk` (T14) + `explain_cyk` (T17) vào `POST /api/cyk`, trả thêm các trường `cyk`, `explanation`, `complexity`, `accepted`, `membership`.
- [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.

###### 3.2. Cấu trúc JSON trả về từ `POST /api/cyk` (Contract cho T19)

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

###### 3.3. Bảng mã nguyên nhân Rejected (`CYKRejectionReason.code`)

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

##### 4. Công thức thống kê độ phức tạp

Với chuỗi đầu vào độ dài $n$ và văn phạm CNF $G = (V, \Sigma, P, S)$:
- **Số ô bảng tam giác (`table_cells`):** $\frac{n(n + 1)}{2}$ (bằng $0$ khi $n = 0$).
- **Tổng số điểm chia (`split_evaluations`):** $\sum_{\ell=2}^{n} (n - \ell + 1)(\ell - 1) = \frac{n(n^2 - 1)}{6}$.
- **Số phép kết hợp thực tế (`combination_checks`):**
  $$\sum_{\ell=2}^{n} \sum_{i=0}^{n-\ell} \sum_{k=1}^{\ell-1} |T[i, k]| \cdot |T[i+k, \ell-k]|$$
- **Ước lượng độ phức tạp lý thuyết:** Thời gian $O(n^3 \cdot |P|)$ (`estimated_operations` $= n^3 \cdot |P|$, bằng $0$ khi $n = 0$), bộ nhớ $O(n^2 \cdot |V|)$.

---

#### T18 - TV4

Nguồn: [T18 - TV4](tai-lieu-goc.md#source-18).

##### 3. Dữ liệu đầu vào và backpointer

Hàm nhận một đối tượng `CYKResult` do thuật toán CYK hiện có trả về.

Các dữ liệu được sử dụng:

- `accepted`: chuỗi có được chấp nhận hay không.
- `start_symbol`: ký hiệu bắt đầu của grammar.
- `table.tokens`: các token đầu vào.
- `table.size`: số token.
- `table.cell(start, length)`: tập biến tại một ô CYK.
- `traces_for(start, length, variable)`: các backpointer của biến trong ô.

Phần CYK hiện có đã lưu backpointer. T18 sử dụng dữ liệu này
để dựng cây, không bổ sung một bảng backpointer riêng.

Với luật terminal `A → a`, backpointer xác định biến, terminal
và ô tương ứng.

Với luật nhị phân `A → B C`, backpointer chứa:

- Biến cha `A`.
- Vế phải `(B, C)`.
- Ô cha `(start, length)`.
- `split`: độ dài đoạn con bên trái.
- Hai biến con `B` và `C`.

Hai ô con được suy ra:

- Trái: `(start, split)`.
- Phải: `(start + split, length - split)`.

##### 4. Quy ước chỉ số theo slide

Trong hàm đệ quy, đoạn `[i, j]` dùng hai đầu mút,
đánh số từ 1 theo slide.

Khi truy cập bảng CYK hiện có, chuyển đổi:

- `start = i - 1`.
- `length = j - i + 1`.

Với backpointer có độ dài đoạn trái là `split`:

- Vị trí cắt theo slide: `k = i + split - 1`.
- Đoạn trái: `[i, k]`.
- Đoạn phải: `[k + 1, j]`.

Ví dụ đoạn `[2, 4]` có `split = 1`:

- `k = 2`.
- Đoạn trái là `[2, 2]`.
- Đoạn phải là `[3, 4]`.

`split` trong dữ liệu CYK là độ dài đoạn trái,
không phải vị trí cắt tuyệt đối.

##### 5. Cấu trúc cây

`ParseTreeNode` gồm:

- `symbol`: ký hiệu của nút.
- `children`: danh sách con theo thứ tự trái sang phải.
- Metadata truy vết tùy chọn: `start`, `length`, `split`, `rule_rhs`,
  `source`, `left_cell`, `right_cell` và `alternatives_count`.

Các thành phần hỗ trợ:

- `is_leaf`: kiểm tra nút không có con.
- `to_dict()`: chuyển cây và metadata thành dữ liệu tương thích JSON;
  bổ sung `rule_lhs` và `is_leaf` cho giao diện.
- `terminal_yield()`: đọc các lá từ trái sang phải bằng một danh sách
  tích lũy chung, bỏ lá epsilon.

Ví dụ grammar:

    S → A B
    A → a
    B → b

Cây có gốc `S`, hai con lần lượt là `A`, `B`;
`A` có lá `a`, `B` có lá `b`.

Kết quả `terminal_yield()` là `["a", "b"]`.

##### 6. Thuật toán buildParseTree

Tên hàm triển khai là `build_parse_tree`.
`buildParseTree` là alias phục vụ tên đầu ra trong bảng phân công.

Các bước:

1. Kiểm tra đầu vào thuộc kiểu `CYKResult`.
2. Nếu kết quả Rejected, trả về `None`.
3. Nếu chuỗi rỗng được Accepted, tạo gốc là ký hiệu bắt đầu
   với một lá `ε`.
4. Với chuỗi không rỗng, bắt đầu từ ký hiệu bắt đầu
   tại đoạn `[1, n]`.
5. Lấy các backpointer của biến đang truy vết.
6. Chọn backpointer đầu tiên theo thứ tự xác định.
7. Nếu là luật `A → a`, tạo nút `A` với một lá terminal.
8. Nếu là luật `A → B C`, dựng đệ quy hai cây con
   theo hai đoạn do điểm cắt xác định.
9. Ghép hai cây con theo thứ tự trái rồi phải.
10. Kiểm tra chuỗi lá của cây khớp các token đầu vào.

Hàm sử dụng ký hiệu bắt đầu thực tế của grammar,
không cố định tên gốc là `S`.

Cây trả về là cây của grammar CNF được dùng để chạy CYK.

###### Pseudocode dựng cây theo đoạn [i, j]

```text
BUILD(i, j, A):
    start  = i - 1
    length = j - i + 1
    kiểm tra A thuộc table[start, length]
    choices = các backpointer của (start, length, A), sắp xếp xác định
    kiểm tra choices không rỗng
    bp = choices[0]
    kiểm tra biến và tọa độ của bp
    nếu bp là luật terminal:
        kiểm tra length = 1, rule_rhs và token khớp đầu vào
        trả nút A có lá terminal và metadata của bp
    nếu bp là luật nhị phân:
        split = bp.split
        B, C = hai biến con của bp
        kiểm tra 1 <= split < length và hai biến con khớp rule_rhs
        k = i + split - 1
        left  = BUILD(i, k, B)
        right = BUILD(k + 1, j, C)
        trả nút A có hai con left, right và metadata của bp
    báo lỗi nếu source không được hỗ trợ

BUILD_PARSE_TREE(result):
    kiểm tra kiểu đầu vào
    nếu Rejected: trả None
    n = result.table.size
    start_symbol = result.start_symbol
    nếu n = 0: trả gốc có một lá epsilon, không có tọa độ ô DP
    tree = BUILD(1, n, start_symbol)
    kiểm tra chuỗi lá bằng các token đầu vào
    trả tree
```

##### 7. Xử lý grammar mơ hồ

T18 chọn một cây nhất quán.

`CYKResult.traces_for()` sắp xếp các backpointer theo thứ tự
xác định. Hàm dựng cây luôn chọn phần tử đầu tiên.

Vì vậy, việc thay đổi thứ tự lưu các backpointer trong danh sách
không làm thay đổi cây được chọn.

Các lựa chọn còn lại vẫn được giữ trong `CYKResult`.
Hàm không liệt kê tất cả cây và không thay đổi kết quả CYK đầu vào.

##### 8. Xử lý dữ liệu không hợp lệ

- Đầu vào sai kiểu: phát sinh `TypeError`.
- Chuỗi bị từ chối: trả về `None`.
- Thiếu backpointer hoặc backpointer không hợp lệ:
  phát sinh `ValueError`.

Các kiểm tra gồm:

- Biến phải có trong ô đang truy vết.
- Backpointer phải khớp biến và tọa độ ô.
- Luật terminal phải ứng với đoạn dài 1; `rule_rhs` và `entry.token`
  phải khớp token đầu vào. Trace terminal có `token=None` bị từ chối.
- Luật nhị phân phải có hai biến con khớp vế phải.
- `split` phải là số nguyên, không phải boolean,
  và thỏa `1 <= split < length`.
- Chuỗi lá cuối cùng phải khớp token đầu vào.

##### 10. Phân tích bộ nhớ và thời gian

Gọi:

- `n`: số token của chuỗi không rỗng.
- `h`: chiều cao cây.
- `V`: tập biến.
- `P₂`: tập luật nhị phân.

###### Cây đầu ra

Với cây CNF sinh chuỗi gồm `n` token:

- Có `n` lá terminal.
- Có `n` nút biến sử dụng luật terminal.
- Có `n - 1` nút biến sử dụng luật nhị phân.

Tổng số nút là `3n - 1`, nên bộ nhớ cây đầu ra là `O(n)`.

Trường hợp epsilon sử dụng hai nút: ký hiệu bắt đầu và lá `ε`.

Ngăn xếp đệ quy có độ sâu `O(h)`, tối đa `O(n)`.

###### Bảng CYK và backpointer

Bảng biến CYK có giới hạn bộ nhớ `O(n² × |V|)`.

Do giữ nhiều backpointer cho cùng một biến và cùng một ô,
số backpointer nhị phân có thể đạt `O(n³ × |P₂|)`
trong trường hợp xấu nhất.

Đây là dữ liệu đã được thuật toán CYK tạo trước khi dựng cây.
T18 đọc lại dữ liệu này và không sao chép toàn bộ bảng.

###### Chi phí của cách triển khai hiện tại

Việc tạo các nút của một cây cần `O(n)` thao tác,
chưa tính chọn backpointer và kiểm tra chuỗi lá.

`traces_for()` sắp xếp các lựa chọn. Nếu một nút có `d`
lựa chọn, chi phí sắp xếp có thể là `O(d log d)`,
đồng thời cần dữ liệu tạm để chứa kết quả.

`terminal_yield()` dùng một danh sách tích lũy chung, duyệt mỗi nút
một lần, nên có thời gian `O(n)`. Chi phí chọn backpointer vẫn phụ thuộc
số lựa chọn và thao tác sắp xếp trong `traces_for()`.

Vì vậy, `O(n)` là giới hạn bộ nhớ của cây đầu ra;
không phải khẳng định toàn bộ chương trình, bao gồm bảng CYK,
backpointer và dữ liệu tạm, chỉ dùng `O(n)` bộ nhớ.

## 6. Kiến trúc, giao diện, API và triển khai

T01 đặt nền Flask application factory, Blueprint, health endpoint và cấu trúc repo. T10 xây input panel cùng `/api/parse`, `/api/cnf`, `/api/cyk`. T19 render cây và inspector, T20 render bảng tam giác từng bước, T21A nối kết quả thật và xử lý request, T21B kiểm chứng Docker runtime/CI. Giao diện lấy dữ liệu từ API, không tự chạy lại thuật toán CYK.

T21A kiểm tra JSON object, kiểu field, giới hạn xử lý; trả lỗi 400/413 cho dữ liệu hoặc ngân sách sai, 500 cho lỗi nội bộ/validator theo contract. Có timeout 30 giây, chống phản hồi cũ, phục hồi sau lỗi. Giới hạn web 60 token CYK, 2.000 luật ở bước được kiểm tra, ngân sách tổ hợp epsilon 4.096, ngân sách CYK 5.000.000; giới hạn này không phải định nghĩa toán học của CYK.

T21B báo Docker Desktop 4.52.0, Engine 29.0.1, Python 3.11-slim, linux/amd64; cổng 5000, health healthy, aabb accepted, aab rejected, input sai và phục hồi được kiểm chứng. CI chạy Python và Node 22, job docker-build kiểm tra build. Không suy ra T22 Runner đã được thực thi trong container.

Nguồn: [T01 - TV1](tai-lieu-goc.md#source-01), [T10 - TV3](tai-lieu-goc.md#source-10), [T19 - TV4](tai-lieu-goc.md#source-19), [T20 - TV4](tai-lieu-goc.md#source-20), [T21A - TV4](tai-lieu-goc.md#source-21), [T21B - TV1](tai-lieu-goc.md#source-23). Nguồn chính thức Flask/Docker/CI [REF05](danh-muc-tai-lieu-tham-khao.md#ref05), [REF06](danh-muc-tai-lieu-tham-khao.md#ref06), [REF10](danh-muc-tai-lieu-tham-khao.md#ref10) đang chờ TV1 xác nhận.

### 6.1. Dữ liệu và tương tác UI chọn lọc

#### T10 - TV3

Nguồn: [T10 - TV3](tai-lieu-goc.md#source-10).

##### 2. Mục tiêu & Yêu cầu đáp ứng Rubric

1. **Form nhập CFG/chuỗi, ví dụ mẫu, nút chuyển CNF và chạy CYK:**
   - Bộ chọn 4 ví dụ mẫu trực quan (CYK kinh điển, CFG tổng quát có $\varepsilon$/unit/luật dài, Biểu thức số học có toán tử `+`, `*`, `id`, và Mẫu nhiều lỗi cú pháp để demo báo lỗi).
   - Thanh công cụ chèn nhanh ký hiệu `->`, `|`, `ε` tại vị trí con trỏ và bộ đếm số dòng trực tiếp.
   - Đủ 4 nút thao tác: **Phân tích CFG**, **Chuyển sang CNF**, **Chạy CYK**, **Xóa dữ liệu**.
2. **Validate bắt buộc, hiển thị lỗi đúng dòng và giữ lại input để người dùng sửa:**
   - Validate phía client (thiếu văn phạm CFG hoặc thiếu chuỗi khi chạy CYK) và phía server (qua `parseGrammar` của T02/T03).
   - Editor có cột số dòng (`#line-numbers`) đồng bộ cuộn với textarea và **tô đỏ đúng các dòng đang bị lỗi**.
   - Bảng lỗi hiển thị rõ: **Dòng, Cột, Mã lỗi, Nội dung dòng lỗi, Thông điệp và Gợi ý sửa**. Click vào từng lỗi tự động đưa con trỏ về đúng dòng cần sửa, giữ nguyên 100% nội dung người dùng đã nhập.
3. **Hiển thị grammar đã parse, trạng thái xử lý và hướng dẫn cú pháp ngắn:**
   - Thẻ trạng thái động (`Đang chờ dữ liệu`, `Đang xử lý...`, `Parse hợp lệ`, `Đã chuẩn hóa CNF`, `Sẵn sàng chạy CYK`, `Có N lỗi`).
   - Hiển thị thông số $S$, $|V|$, $|\Sigma|$, $|P|$, danh sách luật đã parse, chuỗi đã tách token (kèm cảnh báo nếu chuỗi chứa ký hiệu ngoài $\Sigma$).
   - Khu vực **Hướng dẫn cú pháp CFG nhanh** dạng thu gọn (`<details>`) ngay trong Input Panel.
4. **Kiểm tra với input dài, màn hình nhỏ, lỗi nhiều dòng và thao tác lặp:**
   - Các khung textarea, danh sách lỗi và kết quả đều hỗ trợ cuộn (`overflow: auto`), không vỡ bố cục khi có 35+ dòng.
   - Responsive đầy đủ trên desktop, tablet (`<= 880px`) và mobile (`<= 600px`).
   - Khóa nút bấm (`disabled`) trong lúc gọi API để tránh gửi trùng lặp khi người dùng thao tác nhanh/lặp nhiều lần.

---

##### 3. Các file mã nguồn liên quan

- [`app/routes.py`](../../app/routes.py): Bổ sung API `POST /api/parse`, `POST /api/cnf` (chạy pipeline T04 $\to$ T06 $\to$ T07 $\to$ T08 $\to$ T09), `POST /api/cyk`.
- [`app/templates/index.html`](../../app/templates/index.html): Giao diện Input Panel và Result Panel.
- [`app/static/css/style.css`](../../app/static/css/style.css): Style cho line-numbered editor, highlight dòng lỗi, error list, syntax guide và responsive layout.
- [`app/static/js/app.js`](../../app/static/js/app.js): Logic nạp ví dụ, đồng bộ số dòng, chèn ký hiệu, validate client, gọi `fetch` API, click-to-focus dòng lỗi và render kết quả.
- [`tests/test_input_ui.py`](../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.

---

##### 4. Kịch bản Demo giao diện

Chạy ứng dụng local:
```powershell
.\.venv\Scripts\python.exe run.py
```
Sau đó mở trình duyệt tại `http://localhost:5000` và thực hiện lần lượt:

1. **Kịch bản 1 — Nạp ví dụ hợp lệ & Parse CFG:**
   - Chọn *Ví dụ 1: CYK kinh điển (CNF)* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Phân tích CFG**.
   - Kết quả: Trạng thái chuyển sang **Parse hợp lệ**, hiển thị $S, |V|, |\Sigma|, |P|$, danh sách luật và token `[b, a, a, b, a]`.
2. **Kịch bản 2 — Chuyển đổi CFG tổng quát sang CNF:**
   - Chọn *Ví dụ 2: CFG tổng quát (ε, unit, dài)* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Chuyển sang CNF**.
   - Kết quả: Hiển thị tóm tắt 5 bước chuyển đổi (T04 $\to$ T08), huy hiệu **Đạt chuẩn CNF** từ `validateCNF` (T09) và văn phạm CNF cuối cùng.
3. **Kịch bản 3 — Lỗi nhiều dòng & Giữ lại input để sửa:**
   - Chọn *Ví dụ 4: Mẫu nhiều lỗi cú pháp* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Phân tích CFG**.
   - Kết quả: Các dòng 1–5 được đánh dấu do có lỗi cú pháp hoặc tham chiếu biến chưa khai báo (`A`, `B` ở dòng 1), trong đó các lỗi cú pháp chính nằm ở dòng 2–5. Bảng lỗi bên phải liệt kê chi tiết từng dòng + cột + gợi ý sửa. Click chuột hoặc nhấn **Enter/Space** vào từng lỗi $\to$ con trỏ nhảy thẳng về đúng dòng cần sửa mà không mất dữ liệu.
4. **Kịch bản 4 — Validate thiếu dữ liệu & Chuẩn bị CYK:**
   - Xóa chuỗi ở ô *Chuỗi cần kiểm tra* rồi bấm **Chạy CYK** $\to$ hiển thị lỗi bắt buộc ngay dưới ô chuỗi.
   - Nhập chuỗi chứa ký hiệu ngoài $\Sigma$ $\to$ hiển thị cảnh báo `"Chuỗi chứa ký hiệu ngoài Σ"`.
   - Nhập chuỗi hợp lệ hoặc `ε`, bấm **Chạy CYK** $\to$ chuẩn hóa CNF thành công và hiển thị rõ trạng thái *"CYK chưa tích hợp (đã chuẩn bị CNF)"* (**Lưu ý phạm vi:** T10 chỉ chuẩn bị dữ liệu đầu vào, CNF và token cho CYK; kết quả Accepted/Rejected và bảng DP thuộc T14 trở đi).
5. **Kịch bản 5 — Xóa kết quả cũ khi sửa input & Kiểm tra màn hình nhỏ (Responsive):**
   - Sửa bất kỳ ký tự nào trong văn phạm, ký hiệu bắt đầu hoặc chuỗi (hoặc nạp ví dụ khác) $\to$ kết quả cũ tự động ẩn đi và trạng thái chuyển sang `"Dữ liệu đã thay đổi — vui lòng chạy lại"`.
   - Mở DevTools (F12) chuyển về viewport `390x844` (Mobile) $\to$ bố cục tự xếp thành 1 cột, các nút thao tác dãn đủ chiều rộng, không xuất hiện thanh cuộn ngang toàn trang.

> **Lưu ý về phương pháp kiểm thử UI:** Các hành vi tương tác trình duyệt (click/Enter nhảy dòng lỗi, disable nút khi đang gọi API, xóa kết quả cũ khi sửa input, bố cục responsive `390×844`) được xác nhận qua **kiểm thử thủ công trên trình duyệt** kết hợp ảnh minh chứng trong thư mục `evidence/T10/`; các luồng HTML và API backend được kiểm thử tự động bằng Pytest.

---

#### T19 - TV4

Nguồn: [T19 - TV4](tai-lieu-goc.md#source-19).

##### 4. Contract dữ liệu và quy đổi chỉ số

###### 4.1. Dữ liệu từ API

| Dữ liệu | Nguồn | Cách sử dụng |
| --- | --- | --- |
| `explanation.membership` | T17 | Nhãn Accepted/Rejected |
| `explanation.accepted` | T17 | Màu trạng thái |
| `explanation.summary` | T17 | Nội dung giải thích chính |
| `rejection_reasons` | T17 | Mã và nguyên nhân từ chối |
| `primary_splits` | T17 | Luật và điểm chia tại ô đích |
| `is_ambiguous` | T17 | Cảnh báo grammar mơ hồ |
| `root_derivation_count` | T17 | Số lựa chọn trực tiếp tại gốc |
| `total_derivation_count` | T17 | Tổng số cây đầy đủ do backend đếm |
| `complexity` | T17 | Thống kê và độ phức tạp |
| `parse_tree` | T18 | Cấu trúc cây và production đã chọn |
| `cyk.trace` | CYK và dữ liệu truy vết bàn giao | Backpointer của từng biến trong từng ô |
| `cyk.table.tokens` | CYK | Hiển thị chuỗi con của node |

Accepted trả cây JSON; Rejected trả `parse_tree: null`.

Các phản hồi lỗi CYK cũng có `parse_tree: null`, giúp giao diện xử lý nhất quán.

###### 4.2. Metadata trên node T18

| Trường | Ý nghĩa |
| --- | --- |
| `symbol` | Nhãn node |
| `children` | Các con theo thứ tự trái sang phải |
| `start` | Vị trí bắt đầu từ 0 |
| `length` | Độ dài đoạn |
| `rule_lhs`, `rule_rhs` | Production đã chọn |
| `source` | `binary`, `terminal`, `epsilon` hoặc `token` |
| `split` | Độ dài đoạn trái của luật nhị phân |
| `left_cell`, `right_cell` | Ô con hoặc `null` |
| `is_leaf` | Node không có con |
| `alternatives_count` | Số backpointer trực tiếp tại node |

`alternatives_count` không phải tổng số cây đầy đủ.

Với epsilon, `rule_rhs` là mảng rỗng; `start = null`, `length = 0`. Không có ô DP cho epsilon.

###### 4.3. Quy đổi theo slide

Bảng CYK dùng vị trí bắt đầu từ 0 và độ dài đoạn. Inspector hiển thị thêm đoạn `[i, j]` đánh số từ 1:

```text
i = start + 1
j = start + length

Nếu là luật nhị phân:
    k = i + split - 1
    đoạn trái = [i, k]
    đoạn phải = [k + 1, j]
```

Ví dụ node `B`:

```text
Ô CYK: T[18, 2]
Đoạn theo slide: [19, 20]
Chuỗi con: a b
Production: B → A B
split: 1
Ô trái: T[18, 1] · A
Ô phải: T[19, 1] · B
```

##### 5. Layout và tương tác

###### 5.1. Chuyển dữ liệu thành scene

`annotateTreeWithTraces()`:

1. Duyệt cấu trúc T18 bằng stack.
2. Tạo ID, parent, depth và danh sách con.
3. Giữ nguyên thứ tự con nhận từ API.
4. Lập Map trace theo `(start, length, symbol)`.
5. Đối chiếu `source`, `split`, `rule_rhs` để xác định backpointer đang dùng.

Việc đảo thứ tự các entry trong trace không làm UI chọn nhầm backpointer của cây T18.

###### 5.2. Bố trí cây

`layoutTree()`:

1. Đặt các lá từ trái sang phải.
2. Chọn chiều rộng node dựa trên độ dài nhãn.
3. Giữ khoảng cách ngang giữa các lá.
4. Đặt các tầng cách nhau 88px.
5. Duyệt ngược danh sách node để đặt cha giữa các con.
6. Tạo danh sách cạnh nối cha với con.

Cách duyệt lặp tránh sử dụng đệ quy trong phần layout JavaScript.

###### 5.3. Chọn node và inspector

Node hỗ trợ:

- Click bằng chuột.
- Di chuyển focus bằng Tab.
- Chọn bằng Enter hoặc Space.
- `role="button"`, `tabindex="0"` và `aria-pressed`.

Inspector hiển thị:

- Nhãn node và source.
- Ô CYK `(start, length)`.
- Đoạn `[i, j]` theo slide.
- Chuỗi con.
- Production được chọn.
- Split và hai ô con.
- Số lựa chọn trực tiếp.
- Danh sách backpointer trong API.

Lá terminal hiển thị thêm production tại node cha.

Backpointer đang dùng được đánh dấu **Đang dùng**. Những lựa chọn khác được liệt kê để đọc; UI hiện tại không dựng lại cây thay thế khi xem các lựa chọn này.

###### 5.4. Cây sâu/rộng và khả năng đọc

- Khung cây có thanh cuộn ngang và dọc.
- Zoom giới hạn từ 25% đến 180%.
- **Vừa khung** điều chỉnh theo chiều rộng viewport.
- Mức zoom tối thiểu là 25%, nên cây rất lớn vẫn cần cuộn.
- Màu phân biệt biến, terminal/epsilon và node nhiều backpointer.
- Nhãn dài được rút gọn trên hình; tên đầy đủ có trong tooltip và inspector.
- CSS chuyển inspector xuống dưới cây khi màn hình hẹp.
- Dữ liệu API được đưa vào `textContent` và phần tử DOM/SVG.

###### 5.5. Chi phí xử lý giao diện

Gọi:

- `N`: số node của cây.
- `E`: số cạnh.
- `B`: tổng số backpointer đọc từ trace.

Với kích thước nhãn/production coi là bị chặn:

- Duyệt cây, lập chỉ mục trace và bố trí cây: `O(N + E + B)`.
- Bộ nhớ phụ trợ: `O(N + E + B)`.
- Riêng bước đặt tọa độ: `O(N + E)`.

Mỗi lần chọn node, UI tìm node, cập nhật trạng thái node/cạnh và hiển thị các lựa chọn tương ứng.

Số liệu CYK trong phần thống kê được đọc từ backend, không tính từ layout.

##### 6. Trạng thái và quản lý request

| Trường hợp | Hành vi đã triển khai |
| --- | --- |
| Accepted | Hiện kết luận T17 và cây T18 |
| Rejected | Hiện nguyên nhân T17, thông báo không có cây, vô hiệu toolbar zoom |
| Epsilon | Hiện gốc CNF và lá epsilon, không gán ô DP giả |
| Mơ hồ | Hiện cảnh báo T17, một cây T18 và các backpointer |
| Lỗi cú pháp/API | Dọn cây/explanation, sử dụng vùng lỗi hiện có |
| Sửa grammar, chuỗi hoặc start | Hủy request và dọn kết quả cũ |
| Nạp ví dụ hoặc xóa dữ liệu | Dọn scene, selection, inspector, zoom và explanation |
| Phản hồi cũ đến muộn | Bỏ qua nếu version không khớp |

`AbortController` hủy việc chờ request phía trình duyệt khi đầu vào thay đổi.

`requestVersion` được kiểm tra sau các bước bất đồng bộ, ngăn phản hồi cũ hiển thị trở lại sau khi input đã đổi hoặc reset.

Hủy request phía trình duyệt không có nghĩa backend chắc chắn dừng công việc đã bắt đầu xử lý.

##### 7. Pseudocode

```text
RENDER(data):
    RESET_VIEW()
    hiển thị explanation và complexity từ backend

    nếu data.parse_tree không tồn tại:
        hiển thị thông báo không có cây
        kết thúc

    lập chỉ mục trace theo (start, length, variable)
    duyệt cây bằng stack
    giữ thứ tự con và gắn trace cho node

    đặt lá từ trái sang phải
    duyệt ngược để đặt cha giữa các con

    vẽ node và cạnh SVG
    chọn gốc
    đặt zoom theo chiều rộng khung

SELECT_NODE(id):
    tìm node trong scene
    cập nhật trạng thái chọn trên node và cạnh
    hiển thị metadata, production và các backpointer

INPUT_CHANGED hoặc RESET:
    tăng requestVersion
    hủy request trước bằng AbortController
    dọn cây, inspector, zoom và explanation

SUBMIT:
    lưu version của request mới
    gửi input tới API
    đọc phản hồi JSON

    nếu version không còn khớp:
        bỏ qua

    nếu phản hồi lỗi:
        hiển thị lỗi
    ngược lại:
        chuyển dữ liệu tới view
```

#### T20 - TV4

Nguồn: [T20 - TV4](tai-lieu-goc.md#source-20).

##### 3. Dữ liệu đầu vào và quy ước chỉ số

T20 sử dụng dữ liệu đã có trong JSON của `/api/cyk`:

```text
cyk.table.tokens
cyk.table.size
cyk.table.rows[length - 1][start]
cyk.trace[].start
cyk.trace[].length
cyk.trace[].variable
cyk.trace[].entries[]
```

Các entry dùng `source`, `variable`, `rule_rhs`, `start`, `length`, `token`, `split`, `left_variable` và `right_variable` theo loại terminal hoặc binary.

| Ký hiệu | Ý nghĩa |
| --- | --- |
| `start` | Vị trí bắt đầu, đếm từ 0 |
| `length` | Số token của đoạn |
| `T[start, length]` | Tọa độ ô theo API |
| Đoạn `[i, j]` theo slide | `[start + 1, start + length]`, hai đầu mút đếm từ 1 |
| `split = k` | Độ dài đoạn trái, `1 <= k < length` |
| Ô trái | `T[start, k]` |
| Ô phải | `T[start + k, length - k]` |

Ví dụ: `T[0, 2]` với `split = 1` có hai nguồn `T[0, 1]` và `T[1, 1]`; đoạn theo slide là `[1, 2]`.

Mô hình kiểm tra kích thước bảng và tính nhất quán giữa bảng/trace, sao chép dữ liệu cần dùng và không sửa JSON gốc. Trace đảo thứ tự vẫn cho cùng trình diễn; các entry trùng hoàn toàn được loại trùng.

###### Giới hạn của dữ liệu truy vết

Trace hiện chứa các backpointer thành công, không phải nhật ký thời gian của mọi lần thử luật. T20 trình diễn theo thứ tự `length → start → split` và chỉ thêm biến dựa trên những entry được cung cấp.

Nếu một điểm chia không có entry, giao diện ghi **“Không có phép thêm biến được ghi nhận tại bước này”**. Điều đó không đồng nghĩa toàn ô phải rỗng: ô có thể đã nhận biến ở điểm chia trước. Ví dụ 6 với chuỗi `aaab` thể hiện trường hợp này ở bước cuối.

T20 không tự chạy lại CYK hoặc tự suy ra nguyên nhân thất bại thay cho API.

##### 4. Trạng thái và điều khiển từng bước

| Trạng thái | Hiển thị | Ý nghĩa |
| --- | --- | --- |
| Chưa xét | `—`, nền xám, viền đứt | Chưa đến bước đầu của ô |
| Đang xét | Tập biến hiện tại và nhãn Đang xét | Mới xét một phần điểm chia |
| Đã xét, rỗng | `∅` và nhãn Đã xét | Đã xét hết nhưng không ghi nhận biến |
| Đã xét, khác rỗng | Ví dụ `{ A, S }` | Đã xét hết và có biến |

Ô độ dài 1 có một bước xử lý token. Ô dài hơn có một bước cho mỗi `split`. Tổng số bước là:

```text
n + (n^3 - n) / 6
```

Bộ ảnh giao diện sử dụng các ca ngắn để theo dõi từng bước và một ca 20 token để kiểm tra bảng lớn:

| Số token | Số ô | Số bước |
| --- | --- | --- |
| 0 | 0 | 0 |
| 2 | 3 | 3 |
| 4 | 10 | 14 |
| 5 | 15 | 25 |
| 20 | 210 | 1.350 |

| Điều khiển | Hành vi |
| --- | --- |
| Tiếp theo | Áp dụng entry của bước kế tiếp, tăng con trỏ |
| Trước | Gỡ đóng góp của bước vừa thực hiện, giảm con trỏ |
| Reset bước | Đưa bảng về bước 0, giữ input và cây T19 |
| Xem toàn bộ | Đi thẳng đến trạng thái cuối từ backpointer, không phải bấm qua mọi bước |
| Chọn ô | Đổi inspector, không thay đổi tiến độ |

Mỗi ô lưu số đóng góp theo biến. Nếu nhiều điểm chia cùng thêm `S`, thao tác lùi chỉ xóa `S` khi không còn đóng góp nào từ các bước đã thực hiện. Test Node kiểm tra riêng tình huống này bằng văn phạm `S → SS | a`.

Inspector chỉ liệt kê các luật đã đến trong trình diễn. Các nút ở biên được vô hiệu hóa; điều khiển bỏ qua khi chưa có mô hình hoặc chuỗi có 0 token.

##### 5. Bố cục, bảng lớn và vòng đời kết quả

Bảng dùng CSS Grid, với hàng `n - length + 1`, cột `2 * start + length + 1` và mỗi ô chiếm hai cột. Mỗi ô là một nút có nhãn hỗ trợ đọc màn hình.

Khung bảng cuộn ngang/dọc. Inspector có giới hạn chiều cao và thanh cuộn riêng. Ở chiều rộng không quá 1.100px, inspector chuyển xuống dưới bảng; trên màn hình nhỏ, các nút điều khiển chia thành hai cột. Có thể dùng Tab, phím mũi tên và Enter/Space để thao tác.

Mô hình không tạo sẵn một đối tượng cho mọi bước bậc ba và không sao chép toàn bảng cho từng bước. Mỗi ô lưu khoảng số bước; `stepAt()` tìm ô bằng tìm kiếm nhị phân rồi xác định split. Gọi `B` là số backpointer được giữ, bộ nhớ mô hình là `O(n^2 + B)`, ngoài JSON gốc; DOM có `n(n+1)/2` nút ô. Chi phí render còn phụ thuộc số biến và số entry trong inspector.

| Tình huống | Cách xử lý |
| --- | --- |
| Epsilon | Không tạo ô DP giả; 0 bước; khóa các nút |
| Chuỗi bị từ chối | Vẫn hiển thị bảng và ô rỗng, giữ giải thích của API |
| Sửa grammar/start/chuỗi | Dọn bảng, inspector và cây cũ; hủy hiệu lực yêu cầu đang chờ |
| Nạp ví dụ/Xóa dữ liệu | Về trạng thái chờ, không giữ selection cũ |
| Gửi yêu cầu mới hoặc lỗi | Dọn kết quả T20/T19 trước khi xử lý kết quả mới |
| Phân tích CFG/Chuyển CNF | Dọn vùng bảng và cây, hiển thị kết quả của thao tác tương ứng |
| Phản hồi đến muộn | Dùng AbortController và phiên bản yêu cầu có sẵn để tránh hiện lại kết quả cũ |
| Bảng/trace không nhất quán | Hiện thông báo, không giữ bảng cũ hoặc cho chạy điều khiển |

Nội dung từ dữ liệu được gán bằng DOM và `textContent`, không ghép grammar vào `innerHTML`.

#### T21A - TV4

Nguồn: [T21A - TV4](tai-lieu-goc.md#source-21).

##### 3. Luồng dữ liệu sau tích hợp

1. Giao diện gửi grammar, start_symbol và word dưới dạng JSON object.
2. Route kiểm tra định dạng, kiểu dữ liệu và giới hạn ký tự hiện có.
3. Parser tạo Grammar hoặc trả lỗi có vị trí/gợi ý.
4. Với chuyển CNF/CYK: kiểm tra ngân sách tổ hợp epsilon và chạy pipeline loại epsilon → unit → vô ích → thay terminal → nhị phân hóa.
5. Kiểm tra số luật trung gian và validator CNF.
6. Với CYK: tách token thống nhất, kiểm tra giới hạn token trước chuyển đổi; sau chuyển đổi kiểm tra ngân sách CYK và chỉ chạy nếu validator đạt.
7. Kết quả CYK được dùng cho explanation, backpointer và cây; frontend render cùng dữ liệu đó.

Test tích hợp xác minh token giữa parse/CNF/CYK giống nhau, grammar CNF nhất quán, start dùng trong CYK là start của CNF và dãy lá của cây Accepted khớp chuỗi token.

##### 4. Các sửa đổi chính

###### 4.1. API

`APIInputError` phân biệt lỗi yêu cầu với lỗi chương trình. `_extract_payload()` yêu cầu JSON object, grammar/word là string, start_symbol là string hoặc null. Chuỗi rỗng hoặc grammar sai vẫn được báo theo parser/kiểm tra nghiệp vụ hiện có.

| Trường hợp | HTTP / mã API | Nhãn trên giao diện |
| --- | --- | --- |
| Không phải JSON, JSON hỏng, array/string/number/null thay cho object | 400 / INVALID_JSON | Yêu cầu không hợp lệ |
| Trường dữ liệu sai kiểu | 400 / INVALID_INPUT_TYPE | Sai kiểu dữ liệu |
| Grammar thiếu mũi tên | 400 / MISSING_ARROW | Thiếu mũi tên |
| Thiếu chuỗi để chạy CYK | 400 / EMPTY_WORD | Thiếu chuỗi kiểm tra |
| Vượt giới hạn ký tự | 413 / PAYLOAD_TOO_LARGE | Dữ liệu quá lớn |
| Vượt ngân sách chuyển đổi/CYK | 413 / PROCESSING_LIMIT_EXCEEDED | Dữ liệu vượt giới hạn trình diễn |
| Kết quả chuyển đổi chưa đạt CNF; không gọi CYK | 500 / CNF_VALIDATION_FAILED | Chuyển đổi CNF chưa thành công |
| Ngoại lệ nội bộ; chi tiết stack chỉ ghi log server | 500 / INTERNAL_ERROR | Lỗi máy chủ |

Giao diện hiển thị nhãn, thông báo và gợi ý bằng tiếng Việt. Mã API được giữ nguyên trong phản hồi và thuộc tính `title` để tra cứu kỹ thuật. Với mã chưa có nhãn, giao diện hiển thị “Lỗi chưa xác định” thay vì in mã gốc.

Lỗi `/api/cyk` tiếp tục có explanation, complexity và parse_tree null theo hợp đồng T19. Không trả stack trace hoặc dữ liệu chẩn đoán nội bộ ra giao diện.

###### 4.2. Giới hạn trình diễn web

| Giới hạn | Giá trị và ý nghĩa |
| --- | --- |
| Ký tự grammar/word | Giữ giới hạn cũ 100.000/10.000 ký tự |
| Token CYK | Tối đa 60 token; `id` là một token dù có hai ký tự |
| Số luật CNF | Tối đa 2.000 luật ở đầu vào chuyển đổi và các bước trung gian được kiểm tra |
| Tổ hợp epsilon ước lượng | Tổng `2^k` theo số vị trí nullable mỗi RHS không quá 4.096; chặn trước removeEpsilon |
| Ngân sách CYK | `n^3 × max(1, số luật CNF) <= 5.000.000` |
| Thời gian chờ trình duyệt | 30 giây, bao phủ cả fetch và đọc JSON |

Đo API trước khi đặt giới hạn, cùng grammar mơ hồ `S -> SS | a`: 20 token khoảng 0,020s/250.356 byte; 40 token 0,118s/1.783.944 byte; 60 token 0,451s/5.880.328 byte. Đây là số đo một lần trên máy phát triển, không phải cam kết thời gian cho mọi grammar. Giới hạn giúp kiểm soát cả lượng trace/JSON gửi về UI.

Giới hạn đặt ở route web, không thay đổi các hàm thuật toán dùng trực tiếp trong Python. Hủy fetch ở trình duyệt không tự dừng phép tính server; ngân sách đầu vào là lớp kiểm tra riêng. Đây chưa phải cơ chế hard timeout cho tiến trình server hoặc hàng đợi tác vụ.

###### 4.3. Frontend

- `submitAction()` dùng try/catch/finally, dọn timer và mở khóa nút sau thành công hoặc lỗi.
- Timeout phân biệt với hủy do sửa input/reset; hủy chủ động không hiện lỗi timeout.
- Giữ requestVersion: phản hồi cũ không render, không mở khóa hoặc xóa controller của request mới.
- Phản hồi không phải JSON, sai envelope hoặc lỗi renderer có thông báo và dọn bảng/cây.
- API trả lỗi nhưng danh sách errors rỗng vẫn có thông báo thay thế.
- Nhãn HTTP 500, 413 và lỗi đầu vào được phân biệt; mã kỹ thuật có nhãn tiếng Việt.
- Tăng phiên bản cache app.js thành `21a2`.

#### T21B - TV1

Nguồn: [T21B - TV1](tai-lieu-goc.md#source-23).

##### 4. Kiểm chứng Docker runtime

###### 4.1. Build image

```powershell
docker build -t cfg-cnf-cyk-visualizer:t21b .
```

Kết quả: build thành công và tạo image `cfg-cnf-cyk-visualizer:t21b`.

Minh chứng: [01-docker-build-success.png](../contributions/TV1/evidence/T21B/01-docker-build-success.png)

###### 4.2. Khởi chạy container

```powershell
docker run --detach --name cfg-cnf-cyk-t21b --publish 5000:5000 cfg-cnf-cyk-visualizer:t21b
docker ps
docker inspect --format '{{.State.Health.Status}}' cfg-cnf-cyk-t21b
```

Kết quả:

- Container chạy ổn định.
- Cổng `5000` được ánh xạ thành công.
- Trạng thái Docker health check là `healthy`.

Minh chứng: [02-container-healthy.png](../contributions/TV1/evidence/T21B/02-container-healthy.png)

###### 4.3. Kiểm tra health API

```powershell
Invoke-RestMethod http://127.0.0.1:5000/health
```

Kết quả API:

```text
service                 status
cfg-cnf-cyk-visualizer  healthy
```

Minh chứng: [03-health-api.png](../contributions/TV1/evidence/T21B/03-health-api.png)

##### 5. Kiểm chứng chức năng trong container

Văn phạm sử dụng:

```text
S -> a S b | ε
```

###### 5.1. Chuỗi được chấp nhận

Với chuỗi `aabb`, hệ thống chuyển văn phạm sang CNF, CYK trả về `Accepted`, đồng thời giao diện hiển thị bảng CYK và cây dẫn xuất. Kết quả tại ô đích chứa ký hiệu bắt đầu sau chuẩn hóa.

Minh chứng: [04-docker-accepted-recovery.png](../contributions/TV1/evidence/T21B/04-docker-accepted-recovery.png)

###### 5.2. Chuỗi bị từ chối

Với chuỗi `aab`, CYK trả về `Rejected`. Ô đích của bảng CYK là tập rỗng, trong khi các bước xét và điểm chia vẫn được hiển thị đầy đủ.

Minh chứng kết luận: [05-docker-rejected-result.png](../contributions/TV1/evidence/T21B/05-docker-rejected-result.png)

Minh chứng bảng CYK: [05-docker-rejected-table.png](../contributions/TV1/evidence/T21B/05-docker-rejected-table.png)

###### 5.3. Dữ liệu văn phạm không hợp lệ

Dữ liệu thử:

```text
S a S b
```

Hệ thống không chạy thuật toán với dữ liệu sai, thông báo đúng vị trí lỗi tại dòng 1, cột 1, phân loại lỗi là `Thiếu mũi tên` và đưa ra gợi ý cú pháp hợp lệ.

Minh chứng: [06-docker-grammar-error.png](../contributions/TV1/evidence/T21B/06-docker-grammar-error.png)

###### 5.4. Phục hồi sau lỗi

Sau khi sửa văn phạm về dạng hợp lệ và chạy lại chuỗi `aabb`, hệ thống tiếp tục trả về `Accepted` mà không cần tải lại trang. Điều này xác nhận lỗi đầu vào không làm giao diện bị khóa hoặc làm hỏng trạng thái của lần chạy tiếp theo.

Minh chứng: [04-docker-accepted-recovery.png](../contributions/TV1/evidence/T21B/04-docker-accepted-recovery.png)

##### 7. Cập nhật CI

Workflow `.github/workflows/ci.yml` được bổ sung:

1. Cài đặt Node.js 22 bằng `actions/setup-node@v4`.
2. Chạy kiểm thử JavaScript bằng `node --test tests/*.cjs`.
3. Chạy kiểm thử Python bằng `python -m pytest -v`.
4. Giữ job `docker-build` để xác nhận Docker image build được trên môi trường CI.

Minh chứng thay đổi cấu hình: [09-ci-node-setup-diff.png](../contributions/TV1/evidence/T21B/09-ci-node-setup-diff.png)

Trạng thái GitHub Actions sẽ được xác nhận sau khi đẩy nhánh lên GitHub và mở pull request.

##### 9. Hạn chế và công việc còn lại

- Cần xác nhận các job GitHub Actions chuyển sang trạng thái xanh sau khi mở pull request.
- Timeout phía trình duyệt chỉ ngừng chờ phản hồi, không trực tiếp hủy tác vụ đang chạy trên máy chủ.
- JFLAP không được cài trong Docker image vì chỉ dùng làm công cụ đối chứng độc lập, không phải thành phần chạy của sản phẩm.
- Cần lưu thêm ảnh GitHub Actions sau khi toàn bộ job CI hoàn tất.

## 7. Kiểm thử và đánh giá chất lượng

Các báo cáo task sử dụng mốc khác nhau, không cộng số test toàn dự án giữa các giai đoạn. T05 có 80 test tham số hóa từ 46 hạng mục; T04 52, T09 53, T15 28, T16 73 test riêng; T16 báo 75/75 cặp và 381/381 phép so sánh 3 chiều toán học–Earley–CYK; T21A 44 pytest và 8 Node test riêng; T21B 816 Python và 26 JavaScript. T22 bổ sung 25 matrix + 5 determinism/mutation + 25 runner = 55 test Python; 871/871 Python và 26/26 JS tại mốc T22, không phải số mới nhất mặc định sau T23. Một số Python test gọi Node test nên không cộng thành số test độc lập.

T22 đọc JUnit XML, tổng hợp PASS/FAIL/ERROR/SKIP, xuất JSON/Markdown/XML/log, trả exit code 1 với lỗi chủ đích. Ba lượt thường đều PASS, thời gian 27,658/24,758/25,212 giây; môi trường Python mới 29,238 giây, dùng OS/Node có sẵn. Năm hash seed × năm kịch bản = 25 tiến trình bên trong một test. Kiểm chứng hữu hạn không phải chứng minh tương đương cho mọi grammar.

Nguồn: [T05 - TV2](tai-lieu-goc.md#source-05), [T15 - TV1](tai-lieu-goc.md#source-15), [T16 - TV2](tai-lieu-goc.md#source-16), [T21A - TV4](tai-lieu-goc.md#source-21), [T21B - TV1](tai-lieu-goc.md#source-23), [T22 - TV5](tai-lieu-goc.md#source-24), [T23 - TV3](tai-lieu-goc.md#source-25). [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF09](danh-muc-tai-lieu-tham-khao.md#ref09), [REF11](danh-muc-tai-lieu-tham-khao.md#ref11).

### 7.1. Bảng ma trận và minh chứng chọn lọc

#### T05 - TV2

Nguồn: [T05 - TV2](tai-lieu-goc.md#source-05).

##### 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)

Để không chỉ đếm số test pass mà chứng minh được *vì sao kết quả đúng*, T05 áp dụng 4 nguyên tắc xác định kết quả mong đợi (*Test Oracle*):

1. **Đối chiếu trực tiếp đặc tả & Định lý lý thuyết:**
   - Parser: đối chiếu quy ước token trong `app/services/tokenizer.py` (`VARIABLE: [A-Z][0-9]*'*`, `TERMINAL: id|num|[a-z0-9]`, `ARROW`, `PIPE`, `EPSILON`), quy ước chuẩn hóa `normalizer.py` và 11 mã lỗi `ErrorCode` trong `diagnostics.py`.
   - `removeEpsilon`: đối chiếu Định lý 5.3 [1], [2], [3] (tập biến nullable, tổ hợp $2^k - 1$, điều kiện tạo `S0` và bảo toàn $\varepsilon$).
2. **Kiểm chứng hậu điều kiện bất biến (*Postcondition Invariants*):** Hàm `_assert_epsilon_invariants` kiểm tra tự động sau mỗi ca test `removeEpsilon`:
   - Không tồn tại luật $A \to \varepsilon$ cho bất kỳ $A \neq S_{\text{new}}$ nào.
   - Nếu tồn tại $S_{\text{new}} \to \varepsilon$ thì bắt buộc $S_{\text{old}} \in \text{nullable}$, `log.preserves_epsilon == True`, và $S_{\text{new}}$ **không xuất hiện** ở vế phải của bất kỳ luật nào.
3. **Đối chứng bảo toàn ngôn ngữ tự động bằng BFS:** Hàm `_derive_bounded_language` dùng tìm kiếm theo chiều rộng (BFS) theo dẫn xuất trái nhất để sinh tập mọi chuỗi terminal độ dài $\le 4$ (kể cả `()` cho $\varepsilon$ và các token `id`, `num`) từ cả CFG gốc $G$ lẫn CFG sau xử lý $G'$, khẳng định `orig_lang == new_lang`.
4. **Kiểm chứng khép kín (*Round-trip*), bất biến & tính xác định:**
   - Serialize `result.grammar` về lại văn bản CFG rồi gọi `parseGrammar` để chứng minh đầu ra của T04 tương thích 100% với cú pháp của T02/T03.
   - Chụp `copy.deepcopy(grammar)` trước/sau để chứng minh không có *mutation*.
   - Chạy lặp 5 lần để khẳng định đầu ra JSON hoàn toàn xác định (*deterministic*).

---

##### 4. Ma trận kiểm thử chi tiết (Expected / Actual / Pass–Fail)

Toàn bộ ma trận gồm **46 hạng mục Test Case (`TC-PV01..10`, `TC-PI01..15`, `TC-RE01..13`, `TC-IN01..08`)**, khi triển khai với `@pytest.mark.parametrize` tạo thành **80 ca kiểm thử tự động** trong `tests/test_parser_epsilon.py`.

###### 4.1. Nhóm A — Parser CFG: Hợp lệ & Biên hợp lệ (`TestParserValidMatrix` — 10 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-PV01` | Hợp lệ / Biên | Nhiều dòng cùng biến + luật trùng: `S -> id \| id`, `S -> num \| ε`, `S -> id \| ε` | `success=True`, gộp còn 3 luật duy nhất `{("id",), ("num",), ()}` | Đúng 3 luật, không trùng lặp | **PASS** |
| `TC-PV02` | Hợp lệ | Terminal `id`/`num` xen biến: `S -> A id B num`, `A -> id`, `B -> num` | `terminals={"id", "num"}`, RHS `("A", "id", "B", "num")` | Khớp hoàn toàn | **PASS** |
| `TC-PV03` | Biên | Tách tham lam `S -> idnum \| mid \| AidB` vs cách `S -> i d \| n u m` | Tham lam tách `("id","num")`, `("m","id")`, `("A","id","B")`; có cách tách từng ký tự đơn | Khớp hoàn toàn (ghi nhận hạn chế ở Mục 6) | **PASS** |
| `TC-PV04` | Hợp lệ | Terminal chữ số `0`, `1` và biến phức hợp `S0`, `A1'`, `B2''` | `variables={"S0","A1'","B2''"}`, `terminals={"0","1"}`, `start="S0"` | Khớp hoàn toàn | **PASS** |
| `TC-PV05` | Biên | Dòng rỗng xen kẽ và xuống dòng LF (`\n`), CRLF (`\r\n`), CR (`\r`) | Cả 3 kiểu cho `Grammar.to_dict()` y hệt nhau | Trùng khớp 100% | **PASS** |
| `TC-PV06` | Hợp lệ | Chuẩn hóa `→`, `｜`, `\t`, NBSP (`\u00a0`) so với ASCII chuẩn | `to_dict()` bằng nhau giữa bản Unicode và bản ASCII | Trùng khớp 100% | **PASS** |
| `TC-PV07` | Biên | Có dòng rỗng đầu file: `\n   \nE -> id\nS -> num` | `start_symbol` mặc định là biến vế trái hợp lệ đầu tiên `"E"` | `start_symbol == "E"` | **PASS** |
| `TC-PV08` | Biên | Truyền `start_symbol="  A  "` có khoảng trắng bao quanh | Tự `.strip()`, `success=True`, `start_symbol == "A"` | `start_symbol == "A"` | **PASS** |
| `TC-PV09` | Hợp lệ | Tham chiếu tiến & đệ quy tương hỗ `S -> B`, `B -> A`, `A -> S \| id` | Không báo lỗi biến chưa khai báo, `production_count() == 4` | `success=True`, 4 luật | **PASS** |
| `TC-PV10` | Biên | Biên quy ước regex biến: `S -> A'1`, `A' -> id` | Tách thành biến `A'` + terminal `1` (`("A'", "1")`) | Khớp hoàn toàn (ghi nhận ở Mục 6) | **PASS** |

###### 4.2. Nhóm B — Parser CFG: Không hợp lệ & Lỗi theo dòng (`TestParserInvalidMatrix` — 42 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-PI01` | Không hợp lệ / Biên | Input rỗng / chỉ khoảng trắng (`""`, `"   "`, `"\t\r\n"`, `"\n\n"`) | `success=False`, `grammar=None`, `EMPTY_INPUT` ở dòng 1 | 4/4 biến thể đúng | **PASS** |
| `TC-PI02` | Không hợp lệ / Biên | Input sai kiểu (`None`, `123`, `["S -> a"]`, `{"S": "a"}`) | `INVALID_INPUT_TYPE`, không crash | 4/4 biến thể đúng | **PASS** |
| `TC-PI03` | Không hợp lệ | Thiếu mũi tên dòng 2: `S -> a\nA b` | `MISSING_ARROW`, `line=2`, `content="A b"` | Đúng dòng 2 và mã lỗi | **PASS** |
| `TC-PI04` | Không hợp lệ / Biên | Thừa mũi tên có Unicode & space: `"  S  →  A  →  a"` | `MULTIPLE_ARROWS`, `line=1`, `column=12` (cột gốc) | Đúng cột gốc `12` | **PASS** |
| `TC-PI05` | Không hợp lệ | 5 dạng vế trái sai (`a -> b`, `id -> a`, `AB -> a`, `-> a`, `ε -> a`) | `INVALID_LHS` cho cả 5 trường hợp | 5/5 biến thể đúng | **PASS** |
| `TC-PI06` | Không hợp lệ | Vế phải rỗng (`S ->`, `S →   `) | `EMPTY_RHS` | 2/2 biến thể đúng | **PASS** |
| `TC-PI07` | Không hợp lệ / Biên | Production rỗng (`\| a`, `a \|`, `a \|\| b`, `a ｜ ｜ b`, `\| a \|`) | `EMPTY_PRODUCTION` (riêng `\| a \|` trả đủ 2 lỗi) | 5/5 biến thể đúng | **PASS** |
| `TC-PI08` | Không hợp lệ | `ε` không đứng riêng (`aε`, `εa`, `A ε B`, `ε ε`) | `INVALID_EPSILON` cho cả 4 trường hợp | 4/4 biến thể đúng | **PASS** |
| `TC-PI09` | Không hợp lệ / Biên | Ký hiệu lạ chưa hỗ trợ (`@`, `#`, `$`, `%`, `!`, `[`, `λ`) *(cập nhật sau bản fix hỗ trợ toán tử `+ - * / ( )`)* | `INVALID_SYMBOL`, kèm thông điệp chứa ký hiệu và gợi ý sửa | 7/7 biến thể đúng | **PASS** |
| `TC-PI10` | Không hợp lệ | Biến chưa khai báo lặp nhiều chỗ (`S -> B B\nA -> B`) | 3 lỗi `UNDEFINED_VARIABLE` tại `(1,6)`, `(1,8)`, `(2,6)` | Khớp chính xác 3 tọa độ | **PASS** |
| `TC-PI11` | Biên (lỗi dây chuyền) | Dòng khai báo hỏng cú pháp: `S -> A\nA -> @` | Ghi nhận 2 lỗi: `(1, UNDEFINED_VARIABLE)` và `(2, INVALID_SYMBOL)` | Khớp thực tế (phân tích ở Mục 6) | **PASS** |
| `TC-PI12` | Không hợp lệ / Biên | `start_symbol` sai (`"X"`, `""`, `"   "`, `123`) | `INVALID_START_SYMBOL`, không crash | 4/4 biến thể đúng | **PASS** |
| `TC-PI13` | Không hợp lệ | 5 lỗi khác loại trên nhiều dòng xen dòng rỗng | Giữ đúng số dòng gốc `1, 3, 5, 6, 8` và sắp tăng dần | Khớp hoàn toàn | **PASS** |
| `TC-PI14` | Biên | Ánh xạ cột gốc sau chuẩn hóa `"   S   →  id  ｜  @"` | `INVALID_SYMBOL` tại cột `19` (vị trí `@` trên chuỗi gốc) | `column == 19` | **PASS** |
| `TC-PI15` | Không hợp lệ | Phủ đủ cả 11 giá trị `ErrorCode` & kiểm tra JSON serialization | Kích hoạt đủ `11/11` `ErrorCode`, `json.dumps` hợp lệ | 11/11 mã lỗi PASS | **PASS** |

###### 4.3. Nhóm C — `removeEpsilon`: Ma trận trực tiếp / gián tiếp / biên (`TestRemoveEpsilonMatrix` — 13 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-RE01` | Hợp lệ | `ε` trực tiếp ở biến thường: `S -> id A`, `A -> num \| ε` | `nullable={A}`, không tạo `S0`, `S -> id A \| id`, `A -> num` | Khớp hoàn toàn | **PASS** |
| `TC-RE02` | Hợp lệ | `ε` gián tiếp 4 tầng: `S->A->B->C->D->a\|ε` | `iterations=[["D"],["C"],["B"],["A"],["S"]]`, giữ `S -> ε` (không cần `S0`) | Hội tụ đúng 5 lượt | **PASS** |
| `TC-RE03` | Biên (mũ $2^k$) | 4 biến nullable liên tiếp `S -> A B C D` | `S` có đúng $2^4 - 1 = 15$ luật khác rỗng + `S -> ε` (16 luật), không tạo `S0` | Đúng 16 luật, 0 trùng | **PASS** |
| `TC-RE04` | Biên (lọc trùng) | Cùng biến nullable lặp `S -> A A A A`, `A -> id \| ε` | `S` gộp còn 4 luật khác rỗng (`AAAA`, `AAA`, `AA`, `A`) + `S -> ε`, không tạo `S0` | Đúng 5 luật | **PASS** |
| `TC-RE05` | Biên (chu trình) | Chu trình 3 biến có `ε`: `A->B->C->A\|ε`, `S->A id` | Dừng sau 3 lượt `[["C"],["B"],["A"]]`, `S -> A id \| id` | Dừng đúng, khớp kết quả | **PASS** |
| `TC-RE06` | Biên (chu trình) | Chu trình 3 biến không có `ε`: `A->B->C->A`, `S->A\|id` | Dừng ngay lượt 1, `nullable=∅`, văn phạm giữ nguyên | Không lặp vô hạn | **PASS** |
| `TC-RE07` | Hợp lệ | Bảo toàn `S -> ε` khi `S` không ở RHS (`S -> AB`, `A->id\|ε`, `B->num\|ε`) | Giữ nguyên `S`, thêm `S -> ε`, `fresh_start_created=False`, `preserves_epsilon=True` | Khớp hoàn toàn | **PASS** |
| `TC-RE08` | Hợp lệ / Biên | Bảo toàn `S -> ε` khi `S` có ở RHS (`S -> a S b \| ε`) | Tạo `S0 -> S \| ε`, `S -> aSb \| ab`, `S0` không ở RHS | Khớp hoàn toàn | **PASS** |
| `TC-RE09` | Biên | `S` ở RHS nhưng `S ∉ nullable` (`S -> id S \| num`) | Giữ nguyên `S`, không tạo `S0` theo chuẩn Hopcroft (`preserves_epsilon=False`) | Khớp hoàn toàn | **PASS** |
| `TC-RE10` | Biên (trùng tên) | Grammar đã có sẵn `S0`, `S1` và cần tạo start mới: `S -> S0 S1 S \| ε` | Sinh tên mới `S2`, không ghi đè `S0`, `S1` | `start_symbol == "S2"` | **PASS** |
| `TC-RE11` | Biên | Văn phạm chỉ sinh `ε` (`S -> ε`) và gián tiếp (`S -> A`, `A -> ε`) | `S -> ε` giữ nguyên không tạo `S0`; biến `A` hết luật sinh cảnh báo | Khớp hoàn toàn | **PASS** |
| `TC-RE12` | Biên | Văn phạm rỗng `Grammar()` | Không crash, trả bản sao mới, có warning, `0 → 0` luật | Khớp hoàn toàn | **PASS** |
| `TC-RE13` | Hợp lệ | Văn phạm sạch không `ε`, `S` không ở RHS (`S->AB`, `A->id`, `B->num`) | Không tạo `S0`, `added_rules=[]`, `removed_rules=[]` | Không thay đổi thừa | **PASS** |

###### 4.4. Nhóm D — Tích hợp đầu–cuối `parseGrammar → removeEpsilon` (`TestParserEpsilonIntegrationMatrix` — 15 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-IN01` | Tích hợp | ASCII chuẩn vs Unicode (`→`, `｜`, `\u00a0`, CRLF, dòng rỗng, luật trùng) qua toàn luồng | Output JSON `removeEpsilon(...).to_dict()` trùng khớp 100% | Khớp tuyệt đối | **PASS** |
| `TC-IN02` | Tích hợp | Terminal `id`/`num` đi qua `parseGrammar → removeEpsilon` (`E -> T A`, `T -> id\|num`, `A -> id T A\|ε`) | Token `id`/`num` giữ nguyên nguyên khối trong mọi biến thể | Khớp hoàn toàn | **PASS** |
| `TC-IN03` | Tích hợp / Biên | **Round-trip:** serialize output `removeEpsilon` (4 grammar gồm `S0`, `S2`, `id`, `num`, `ε`) rồi gọi lại `parseGrammar` | Parse thành công cả 4/4 và `to_dict()` giống hệt bản gốc | 4/4 ca PASS | **PASS** |
| `TC-IN04` | Tích hợp | **Bảo toàn ngôn ngữ:** BFS sinh chuỗi độ dài $\le 4$ trước & sau `removeEpsilon` trên 5 grammar (có `id`/`num`/`ε`) | `orig_lang == new_lang` trên cả 5/5 văn phạm | 5/5 ca PASS | **PASS** |
| `TC-IN05` | Tích hợp / Biên | **Bất biến đầu vào:** snapshot `deepcopy` trước/sau khi gọi `addFreshStart` và `removeEpsilon` | `Grammar` sau `parseGrammar` không bị mutate bất kỳ thuộc tính nào | Không mutation | **PASS** |
| `TC-IN06` | Tích hợp / Biên | **Determinism:** chạy lặp 5 lần `parseGrammar → removeEpsilon` | Cả 5 kết quả `to_dict()` bằng nhau tuyệt đối | 5/5 giống hệt | **PASS** |
| `TC-IN07` | Không hợp lệ | Truyền `parse_result.grammar` (`None`) từ input lỗi vào `removeEpsilon` | Ném `TypeError` rõ ràng, không xử lý dữ liệu lỗi | Raise `TypeError` | **PASS** |
| `TC-IN08` | Biên (hợp đồng T06) | Grammar có sẵn `S -> A` và sinh thêm self-loop `A -> A` | Không log thừa `S -> A` trong `added_rules`; giữ `A -> A` cho T06 | Khớp hợp đồng T06 | **PASS** |

---

##### 6. Phân tích lỗi phát hiện, hành vi biên và hạn chế hiện tại

Quá trình kiểm thử chéo Parser (T02/T03) và `removeEpsilon` (T04) ghi nhận **1 lỗi tự viết test đã sửa ngay** và **6 hạn chế/hành vi biên quan trọng** của hệ thống hiện tại:

###### 6.1. Lỗi phát hiện và xử lý trong quá trình viết test T05
- Ở lần chạy đầu tiên, `test_pv03_multichar_terminals_adjacent_greedy_and_spaced` thất bại (`1 failed, 79 passed`) do chuỗi mẫu `"S -> idnum | mid | AidB"` dùng hai biến `A`, `B` nhưng chưa khai báo luật sinh cho `A`, `B`, khiến `parseGrammar` báo chính xác `UNDEFINED_VARIABLE`. Sau khi bổ sung `A -> a` và `B -> b`, cả **80/80 test T05** và **242/242 test toàn dự án** đều PASS.

###### 6.2. Phân tích 6 hạn chế & hành vi biên của hệ thống hiện tại

| STT | Module | Hạn chế / Hành vi phát hiện | Minh chứng TC | Tác động & hướng xử lý |
|---|---|---|---|---|
| 1 | `tokenizer.py` | **Tách tham lam `id`/`num` không theo ranh giới từ:** regex `id\|num\|[a-z0-9]` tách `mid` thành `("m", "id")` thay vì `("m", "i", "d")`. | `TC-PV03` | Người dùng muốn nhập hai terminal đơn `i`, `d` kề nhau bắt buộc phải cách bằng khoảng trắng (`i d`). Cần ghi rõ trong hướng dẫn cú pháp ở UI (T10). |
| 2 | `tokenizer.py` | **Chưa hỗ trợ ký hiệu `λ` và một số ký hiệu đặc biệt (`%`, `!`, `[`, …):** Ký hiệu ngoài tập cho phép bị báo `INVALID_SYMBOL`, còn chữ `"epsilon"` bị tách thành 7 ký tự thường. *(Đã nâng cấp hỗ trợ `+`, `-`, `*`, `/`, `(`, `)` ở nhánh `fix/tokenizer-cnf-consistency`.)* | `TC-PI09` | Đã nhập trực tiếp được `E -> E + T \| T`, `F -> ( E ) \| id` và `S -> ( S ) \| ε`. Nếu cần dùng `λ`, nhóm có thể bổ sung chuẩn hóa `λ → ε` sau. |
| 3 | `tokenizer.py` | **Thứ tự số và dấu nháy trong tên biến:** Regex `[A-Z][0-9]*'*` nhận `A1'` là 1 biến nhưng tách `A'1` thành biến `A'` + terminal `1`. | `TC-PV10` | Cần quy ước thống nhất trong tài liệu và form nhập (chỉ số số đặt trước dấu nháy, vd `S0`, `A1'`). |
| 4 | `parser.py` | **Lỗi thứ cấp `UNDEFINED_VARIABLE` khi dòng khai báo hỏng cú pháp:** Với `S -> A\nA -> @`, vì dòng 2 lỗi nên `A` không được đăng ký vào `declared_variables`, kéo theo báo thêm `UNDEFINED_VARIABLE` cho `A` ở dòng 1. | `TC-PI11` | Không làm crash chương trình và có gợi ý sửa, nhưng người dùng có thể thấy 2 lỗi cho 1 nguyên nhân gốc. Có thể cải thiện sau bằng cách đăng ký trước LHS hợp lệ của các dòng lỗi vế phải. |
| 5 | `remove_epsilon.py` | **Tăng trưởng mũ $O(2^k)$ số luật sinh:** Với 4 biến nullable liên tiếp (`S -> A B C D`), số luật tăng từ 1 lên 15 ($2^4 - 1$). | `TC-RE03` | Bản chất lý thuyết của loại $\varepsilon$-production; với grammar lớn nhiều biến nullable có thể gây chậm ở thực nghiệm (T23). |
| 6 | `remove_epsilon.py` | **Chưa dọn biến hết luật sinh và unit self-loop trong cùng bước:** `S -> ε` để lại `S` rỗng luật sinh (có warning); `A -> SA` tạo self-loop `A -> A`. | `TC-RE11`, `TC-IN08` | Đúng theo ranh giới thiết kế pipeline; bắt buộc phải chạy nối tiếp `removeUnit` (T06) và `removeUseless` (T07) trước khi đưa vào `validateCNF` (T09) và CYK. |

---

#### T15 - TV1

Nguồn: [T15 - TV1](tai-lieu-goc.md#source-15).

##### 3. Trường hợp được bao phủ

- Grammar chuẩn và grammar đã ở CNF.
- Chu trình unit/nullable.
- Ngôn ngữ rỗng.
- Luật trùng.
- Luật trùng được tạo ra giữa các bước khi nhiều unit rule cùng kéo một luật terminal lên.
- Loại đồng thời biến và terminal không reachable.
- Tránh ghi đè khi tên `S0` đã tồn tại và cần tạo start symbol mới.
- Nhiều lỗi CNF cùng lúc.
- Trùng tên biến trung gian `T_A`, `T_A_1`, `B1`, `B2`.
- Grammar có tập biến và terminal giao nhau.
- Tính xác định của báo cáo pipeline.
- Grammar đầu vào không bị thay đổi sau từng hàm chuyển đổi.
- Luồng tích hợp CFG → CNF → CYK.

##### 4. Idempotence và bảo toàn ngôn ngữ

Pipeline được chạy lần hai trên output CNF của lần đầu. Test yêu cầu:

- lần hai vẫn `success=True` và `is_cnf=True`;
- không có error;
- output tiếp tục vượt qua `validateCNF`;
- kết quả membership của CYK giống nhau trên tập chuỗi đại diện và toàn bộ
  chuỗi `a/b` có độ dài từ 0 đến 6.

Tên start symbol hoặc biến trung gian có thể được chuẩn hóa lại giữa hai lần,
vì vậy idempotence được đánh giá theo tính hợp lệ và ngôn ngữ, không buộc tên
biến phụ phải giống tuyệt đối.

##### 5. Kết quả tự động

- Test riêng T15: **28 passed / 0 failed — Pass rate 100%**.
- Toàn bộ dự án tại lần kiểm chứng lại: **816 passed / 0 failed — Pass rate 100%**.
- Không phát hiện hồi quy trong các task T01–T14.
- `git diff --check`: không có lỗi whitespace.

###### Lỗi và khoảng trống

- Không phát hiện lỗi sản phẩm mới trong phạm vi kiểm thử tự động.
- Test hữu hạn không thay thế chứng minh hình thức bảo toàn ngôn ngữ cho mọi
  CFG và mọi độ dài chuỗi.
- Chưa thực hiện benchmark hiệu năng với grammar cực lớn.

#### T16 - TV2

Nguồn: [T16 - TV2](tai-lieu-goc.md#source-16).

##### 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)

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

##### 4. Ma trận kiểm thử CYK (phục vụ R20)

File `tests/test_cyk.py` gồm **7 lớp kiểm thử** với tổng cộng **73 ca kiểm thử tự động** (`73/73 PASS` trong `0.47s`).

###### 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`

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

###### 4.2. Chi tiết các hạng mục kiểm thử trọng tâm (Expected / Actual / Pass–Fail)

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

##### 5. Báo cáo so sánh Membership giữa CFG gốc và CNF sau chuyển đổi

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

##### 7. Kết quả chạy kiểm thử tự động & Phân tích lỗi / khoảng trống

###### 7.1. Lệnh chạy kiểm thử và kết quả toàn dự án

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

###### 7.2. Báo cáo độ phủ mã nguồn (Code Coverage — `pytest-cov`)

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

###### 7.3. Lỗi phát hiện, khoảng trống coverage và lưu ý tích hợp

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

#### T22 - TV5

Nguồn: [T22 - TV5](tai-lieu-goc.md#source-24).

##### 6. Test Matrix

###### 6.1. Parser và Diagnostics

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-01 | Parse CFG hợp lệ | Đúng biến, terminal và số luật | PASS |
| T22-02 | Unicode arrow | Chuẩn hóa thành công | PASS |
| T22-03 | Thiếu dấu mũi tên | MISSING_ARROW | PASS |
| T22-04 | Biến chưa định nghĩa | UNDEFINED_VARIABLE | PASS |
| T22-05 | Start symbol sai | INVALID_START_SYMBOL | PASS |

Kết quả: 5/5 PASS.

###### 6.2. CNF Pipeline

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-06 | Loại epsilon | CNF hợp lệ, bảo toàn các chuỗi kiểm tra | PASS |
| T22-07 | Loại luật đơn vị | Không còn unit production | PASS |
| T22-08 | Loại non-generating | Loại biến không sinh được | PASS |
| T22-09 | Loại unreachable | Loại ký hiệu không tiếp cận | PASS |
| T22-10 | Thay terminal | Luật sinh đúng cấu trúc CNF | PASS |
| T22-11 | Nhị phân hóa | RHS có độ dài không quá 2 | PASS |
| T22-12 | Grammar đã là CNF | Không thay đổi Grammar | PASS |
| T22-13 | Ngôn ngữ rỗng | Không còn luật sinh, xử lý ổn định | PASS |

Kết quả: 8/8 PASS.

Ngoài việc kiểm tra cấu trúc CNF, các test còn kiểm tra các chuỗi được chấp nhận và bị từ chối, tính generating, reachable và sự bất biến của Grammar ban đầu.

Việc kiểm tra trên tập hữu hạn chuỗi cung cấp minh chứng thực nghiệm nhưng không thay thế chứng minh tương đương ngôn ngữ tổng quát.

###### 6.3. CYK và Parse Tree

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-14 | Chuỗi hợp lệ | Accepted | PASS |
| T22-15 | Chuỗi không hợp lệ | Rejected | PASS |
| T22-16 | Epsilon hợp lệ | Accepted | PASS |
| T22-17 | Epsilon không hợp lệ | Rejected | PASS |
| T22-18 | Terminal nhiều ký tự | Nhận dạng đúng id và num | PASS |
| T22-19 | Văn phạm mơ hồ | Dựng được cây hợp lệ | PASS |
| T22-20 | Terminal yield | Các lá khớp chuỗi đầu vào | PASS |
| T22-21 | Token ngoài bảng chữ cái | Rejected | PASS |

Kết quả: 8/8 PASS.

###### 6.4. API Integration

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-22 | API Parse | HTTP 200, success | PASS |
| T22-23 | API CNF | HTTP 200, is_cnf | PASS |
| T22-24 | API CYK | Accepted và có parse tree | PASS |
| T22-25 | Phục hồi sau request lỗi | Request tiếp theo thành công | PASS |

Kết quả: 4/4 PASS.

###### 6.5. Tổng hợp Test Matrix

| Nhóm kiểm thử | Tổng | PASS | FAIL |
|---|---:|---:|---:|
| Parser | 5 | 5 | 0 |
| CNF | 8 | 8 | 0 |
| CYK và Parse Tree | 8 | 8 | 0 |
| API Integration | 4 | 4 | 0 |
| Tổng | 25 | 25 | 0 |

##### 7. Kiểm thử Determinism và Mutation

###### 7.1. Tính xác định của kết quả

Tính xác định yêu cầu cùng một dữ liệu đầu vào phải cho cùng một kết quả có cấu trúc qua nhiều lần thực thi.

Các dữ liệu được so sánh bao gồm:

- Grammar CNF đã chuẩn hóa.
- Kết quả nhận dạng của CYK.
- Bảng CYK, trace và backpointer.
- Cây phân tích được chọn.

Các thuộc tính biến động theo môi trường như thời gian thực thi không được sử dụng để so sánh tính xác định của thuật toán.

###### 7.2. Kiểm thử giữa các tiến trình

T22-29 kiểm tra kết quả trên các tiến trình Python độc lập với năm giá trị `PYTHONHASHSEED`:

`0, 1, 42, 123, 999`

Năm kịch bản kiểm thử được thực hiện trên năm hash seed, tạo thành 25 tiến trình kiểm chứng.

Mục đích là phát hiện sự phụ thuộc vào thứ tự duyệt các cấu trúc dữ liệu như `set` và `dict`.

Các snapshot CNF, CYK và parse tree được chuyển thành dữ liệu JSON để đối chiếu.

###### 7.3. Kiểm thử Mutation

T22-30 kiểm tra Grammar đầu vào và các Grammar trung gian qua các bước:

1. Remove epsilon productions.
2. Remove unit productions.
3. Remove useless symbols.
4. Replace terminals.
5. Binarization.
6. Validate CNF.
7. Run CYK.
8. Build parse tree.

Test lưu snapshot trước mỗi bước và kiểm tra dữ liệu trước đó không bị thay đổi.

Ngoài ra, test chủ động thay đổi Grammar kết quả để kiểm tra không có sự chia sẻ dữ liệu mutable gây ảnh hưởng đến Grammar ban đầu và các Grammar trung gian.

###### 7.4. Kết quả kiểm thử

| Mã ca | Nội dung | Thực tế |
|---|---|---|
| T22-26 | CNF determinism | PASS |
| T22-27 | CYK determinism | PASS |
| T22-28 | Parse tree determinism | PASS |
| T22-29 | Cross-process determinism | PASS |
| T22-30 | Pipeline no mutation | PASS |

Kết quả: 5/5 PASS.

Thời gian chạy riêng: 26,34 giây.

25 tiến trình kiểm chứng hash seed là các lượt thực thi bên trong một ca Pytest, không được tính thành 25 ca kiểm thử độc lập.

##### 8. Kiểm thử chức năng Test Runner

Test Runner được kiểm thử bằng 25 unit test nhằm xác minh tính chính xác của việc đọc dữ liệu, phân loại, xử lý lỗi và xuất báo cáo.

| Nhóm | Mã ca | Số test | PASS |
|---|---|---:|---:|
| Module classification | R01-R08 | 8 | 8 |
| JUnit XML parser | R09-R15 | 7 | 7 |
| Suite execution | R16-R19 | 4 | 4 |
| Environment và timeout | R20-R22 | 3 | 3 |
| Report generation | R23-R25 | 3 | 3 |
| Tổng | R01-R25 | 25 | 25 |

Các test bao phủ những trường hợp:

- Phân loại đúng module kiểm thử.
- Đọc trạng thái PASS, FAIL, ERROR và SKIP.
- Phát hiện XML không hợp lệ hoặc không chứa test.
- Phát hiện file báo cáo bị thiếu.
- Không báo PASS khi subprocess có exit code khác 0.
- Không báo PASS khi XML chứa test thất bại.
- Xử lý thiếu Node.js, thiếu executable và timeout.
- Lưu stdout, stderr khi xảy ra lỗi.
- Tổng hợp trạng thái thất bại từ các bộ kiểm thử.
- Xuất báo cáo JSON và Markdown.

Kết quả chạy riêng: 25/25 PASS trong 0,69 giây.

Các mã R01-R25 tại mục này là mã test nội bộ của Runner, không phải mã yêu cầu của bảng phân công dự án.

##### 9. Kết quả kiểm thử tổng hợp

###### 9.1. Môi trường thực thi

| Thành phần | Phiên bản |
|---|---|
| Hệ điều hành | Windows |
| Python | 3.11.9 |
| Pytest | 9.2.0 |
| Node.js | 24.20.0 |
| Flask | 3.1.3 |
| pytest-cov | 7.1.0 |
| Commit nền | 01fe99d |
| Nhánh | feature/T22-test-runner |

###### 9.2. Kết quả trước và sau T22

| Giai đoạn | Python tests | JavaScript tests |
|---|---:|---:|
| Trước T22 | 816 | 26 |
| Sau Test Matrix | 841 | 26 |
| Sau Determinism và Mutation | 846 | 26 |
| Sau Unit Test Runner | 871 | 26 |

T22 bổ sung 55 ca kiểm thử Python, gồm 30 test nghiệp vụ và 25 unit test dành cho Runner.

###### 9.3. Kết quả riêng của T22

| Bộ kiểm thử | Tổng | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| Test Matrix | 25 | 25 | 0 | 0 | 0 |
| Determinism và Mutation | 5 | 5 | 0 | 0 | 0 |
| Unit Test Runner | 25 | 25 | 0 | 0 | 0 |
| Tổng | 55 | 55 | 0 | 0 | 0 |

Tỷ lệ PASS: 100%.

Thời gian chạy toàn bộ test riêng T22: 23,25 giây.

###### 9.4. Kết quả toàn dự án

| Module | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| Parser | 186 | 0 | 0 | 0 |
| CNF | 323 | 0 | 0 | 0 |
| CYK | 133 | 0 | 0 | 0 |
| Parse Tree | 46 | 0 | 0 | 0 |
| Integration | 72 | 0 | 0 | 0 |
| API / Application | 4 | 0 | 0 | 0 |
| UI / JavaScript | 78 | 0 | 0 | 0 |
| T22 Test Matrix | 25 | 0 | 0 | 0 |
| T22 Determinism / Mutation | 5 | 0 | 0 | 0 |
| T22 Runner | 25 | 0 | 0 | 0 |

Kết quả theo engine:

| Engine | Tổng | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| Python | 871 | 871 | 0 | 0 | 0 |
| JavaScript | 26 | 26 | 0 | 0 | 0 |

Thời gian Runner: 26,204 giây.

Final result: PASS.

Runner exit code: 0.

Số liệu được báo cáo riêng theo engine vì một số test Python gọi JavaScript tests bên trong. Không diễn giải tổng hai engine là số ca kiểm thử độc lập duy nhất.

##### 10. Kiểm chứng Runner phát hiện lỗi

Một test thất bại có chủ đích được tạo tạm thời:

```python
def test_intentional_failure():
    assert False, "T22 intentional failure verification"
```

Runner được thực thi trên toàn bộ dự án để xác minh khả năng phát hiện lỗi thực tế.

| Tiêu chí | Kỳ vọng | Thực tế |
|---|---|---|
| Python PASS | 871 | 871 |
| Python FAIL | 1 | 1 |
| JavaScript PASS | 26 | 26 |
| Final result | FAIL | FAIL |
| Runner exit code | 1 | 1 |
| Hiển thị nguyên nhân lỗi | Có | Có |
| Xóa test tạm thời | Thành công | Thành công |

Thông báo lỗi ghi nhận:

```text
[FAIL] test_intentional_failure:
AssertionError: T22 intentional failure verification
```

Thời gian thực thi: 33,082 giây.

Kết luận: kiểm chứng đạt yêu cầu. Runner phát hiện đúng lỗi, không báo PASS sai và trả exit code khác 0.

Test lỗi được tạo có chủ đích để đánh giá Runner, không phải regression của thuật toán. File test tạm thời đã được xóa sau khi kiểm chứng.

##### 11. Kiểm thử lặp lại

Runner được thực thi liên tiếp ba lần bằng lệnh:

```powershell
python scripts/run_tests.py --repeat 3 --output-dir reports/t22-repeat
```

| Lượt | Python PASS | JavaScript PASS | Thời gian | Kết quả |
|---|---:|---:|---:|---|
| Run 1 | 871/871 | 26/26 | 27,658s | PASS |
| Run 2 | 871/871 | 26/26 | 24,758s | PASS |
| Run 3 | 871/871 | 26/26 | 25,212s | PASS |

Tổng thời gian: 77,628 giây.

Thời gian trung bình: 25,876 giây.

Cả ba lượt đều không có FAIL, ERROR hoặc SKIP.

Báo cáo JSON của ba lượt được kiểm tra lại bằng script độc lập để xác nhận số lượng test và trạng thái từng engine.

Kết luận: kết quả bộ kiểm thử ổn định trong phạm vi ba lượt thực thi đã kiểm chứng.

##### 12. Kiểm thử trên môi trường sạch

Một Python virtual environment mới được tạo trong thư mục tạm của hệ điều hành.

Quy trình:

1. Tạo virtual environment mới.
2. Cài dependencies từ `requirements.txt`.
3. Kiểm tra dependencies bằng `pip check`.
4. Chạy toàn bộ Test Runner bằng Python của môi trường mới.
5. Lưu báo cáo kết quả.
6. Xóa virtual environment tạm thời.

| Tiêu chí | Kết quả |
|---|---|
| Tạo virtual environment | PASS |
| Cài dependencies | PASS |
| pip check | No broken requirements found |
| Python tests | 871/871 PASS |
| JavaScript tests | 26/26 PASS |
| Runner exit code | 0 |
| Thời gian | 29,238 giây |

Kết quả chứng minh khả năng tái lập kiểm thử trên môi trường Python mới cài đặt.

Môi trường này vẫn sử dụng hệ điều hành Windows và Node.js hiện có trên máy, không tương đương với môi trường Docker hoàn toàn độc lập.

Máy local chưa có Docker CLI hoạt động. Kiểm chứng Runner T22 trong Docker và CI sau tích hợp chưa được xác nhận tại thời điểm lập tài liệu.

## 8. Thực nghiệm và giới hạn

T23 đo trực tiếp bằng `scripts/benchmark_t23.py` trên Python 3.12.10, Windows, 16 luồng logic, 7,77 GB RAM. CNF warmup 3, chạy 15; CYK warmup 2, chạy 9; lấy median. `tracemalloc` đo đỉnh cấp phát Python trong khối đo, không phải RSS/tổng RAM. Sáu CFG đều vượt validator, median 0,2113–0,6713 ms; đỉnh 17,40–71,27 KB. Trường hợp mơ hồ S→SS|a từ 25 lên 50 token tăng 10,73× thời gian; đây là số đo cặp điểm, không đủ kết luận bậc tiệm cận.

Nguồn: [T23 - TV3](tai-lieu-goc.md#source-25) §2–5. Số đo T16 và T21A khác môi trường/phương pháp, không gộp trực tiếp.

#### 3. Thực nghiệm 1: Chuyển đổi CFG $\to$ CNF (Số luật, Thời gian, Bộ nhớ)

#### 3.1. Bảng số liệu đo trên 6 văn phạm đại diện

| Mã | Văn phạm CFG | `\|V\|` trước $\to$ sau | `\|P\|` trước $\to$ sau | Hệ số phình luật | Start sau CNF | Đạt `validateCNF` | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---|---|---:|---:|---:|:---:|:---:|---:|---:|
| `G1` | `S -> a S b \| a b` | `1 → 4` | `2 → 5` | `×2.50` | `S` | Có | `0.2113` | `17.40` |
| `G2` | `S -> a S b \| ε` (Hopcroft `S0`) | `1 → 6` | `2 → 9` | `×4.50` | `S0` | Có | `0.3123` | `29.09` |
| `G3` | Tổng hợp 5 bước (`ε` + unit + useless + dài) | `5 → 5` | `8 → 8` | `×1.00` | `S` | Có | `0.3939` | `33.01` |
| `G4` | Biểu thức số học (`+`, `*`, `()`, `id`, `num`) | `3 → 13` | `7 → 22` | `×3.14` | `E` | Có | `0.5208` | `57.06` |
| `G5` | Ngoặc cân bằng Dyck mơ hồ (`(S) \| SS \| ε`) | `1 → 6` | `3 → 11` | `×3.67` | `S0` | Có | `0.3562` | `33.68` |
| `G6` | Bùng nổ `ε` (4 biến nullable: `S -> ABCD \| x`) | `5 → 11` | `10 → 27` | `×2.70` | `S` | Có | `0.6713` | `71.27` |

![So sánh số luật sinh trước và sau chuẩn hóa CNF](../contributions/TV3/evidence/T23/01-cnf-rule-growth.svg)

#### 3.2. Nhận xét về chuyển đổi CNF
- Tất cả 6/6 văn phạm đều chuyển đổi trong dưới `0.70 ms`, đỉnh cấp phát bộ nhớ Python theo `tracemalloc` `< 72 KB` và vượt qua 100% `validateCNF`.
- Hệ số phình số luật phổ biến nằm trong khoảng **2.5× đến 4.5×** do 2 nguyên nhân chính: (i) thêm biến trung gian cho terminal và nhị phân hóa luật dài (`G1`, `G4`), và (ii) khử tổ hợp biến nullable (`G2`, `G5`, `G6`, trong đó một luật có $k$ biến nullable sinh tối đa $2^k - 1$ biến thể).
- Riêng `G3` có hệ số `×1.00` vì bước loại bỏ ký hiệu vô ích (`U -> z`) và unit production bù trừ phần luật mới sinh khi nhị phân hóa.

---

#### 4. Thực nghiệm 2: Hiệu năng CYK theo độ dài chuỗi $n$ & So sánh lý thuyết

#### 4.1. Bảng số liệu CYK chi tiết

#### A. Văn phạm không mơ hồ `a^k b^k` CNF (`5` luật, Accepted)

| $n$ | Số ô DP $\frac{n(n+1)}{2}$ | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `6` | `21` | `12` | `11` | `0.0805` | `9.77` |
| `10` | `55` | `24` | `19` | `0.1960` | `18.45` |
| `16` | `136` | `42` | `31` | `0.5732` | `38.82` |
| `20` | `210` | `54` | `39` | `1.0116` | `56.62` |
| `30` | `465` | `84` | `59` | `3.2626` | `118.16` |
| `40` | `820` | `114` | `79` | `7.3842` | `201.26` |
| `50` | `1275` | `144` | `99` | `14.2641` | `308.91` |
| `60` | `1830` | `174` | `119` | `24.2858` | `436.05` |

#### B. Biểu thức số học CNF (`22` luật, Accepted)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `5` | `15` | `32` | `19` | `0.1262` | `12.02` |
| `11` | `66` | `121` | `49` | `0.3837` | `30.03` |
| `19` | `190` | `301` | `105` | `1.2666` | `72.00` |
| `29` | `435` | `632` | `199` | `3.9727` | `152.71` |
| `39` | `780` | `1031` | `315` | `7.9247` | `255.23` |
| `49` | `1225` | `1572` | `459` | `14.3038` | `395.56` |
| `59` | `1770` | `2161` | `625` | `26.7876` | `553.41` |

#### C. Văn phạm mơ hồ dày `S -> S S | a` (`2` luật, Accepted)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `5` | `15` | `20` | `25` | `0.0967` | `9.58` |
| `10` | `55` | `165` | `175` | `0.6340` | `42.92` |
| `15` | `120` | `560` | `575` | `2.2211` | `123.75` |
| `20` | `210` | `1330` | `1350` | `5.7563` | `270.39` |
| `25` | `325` | `2600` | `2625` | `13.3543` | `527.38` |
| `30` | `465` | `4495` | `4525` | `22.6939` | `964.23` |
| `40` | `820` | `10660` | `10700` | `60.0499` | `2342.79` |
| `50` | `1275` | `20825` | `20875` | `143.3294` | `4548.00` |

#### D. Chuỗi bị từ chối do sai cấu trúc `a^(k+1) b^(k-1)` (`5` luật, Rejected)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `10` | `55` | `21` | `17` | `0.1886` | `18.16` |
| `20` | `210` | `51` | `37` | `0.9915` | `56.38` |
| `30` | `465` | `81` | `57` | `3.2867` | `117.87` |
| `40` | `820` | `111` | `77` | `7.3898` | `200.97` |
| `50` | `1275` | `141` | `97` | `14.6213` | `308.62` |
| `60` | `1830` | `171` | `117` | `25.2950` | `435.76` |

#### 4.2. Biểu đồ thời gian và đỉnh bộ nhớ

![Thời gian thực thi CYK theo độ dài chuỗi n](../contributions/TV3/evidence/T23/02-cyk-time-vs-n.svg)

![Đỉnh bộ nhớ CYK theo độ dài chuỗi n](../contributions/TV3/evidence/T23/03-cyk-memory-vs-n.svg)

#### 4.3. Đối chiếu tỷ lệ tăng trưởng thực nghiệm với độ phức tạp lý thuyết $O(n^3)$

| Kịch bản | Cặp $(n_1 \to n_2)$ | Tỷ lệ thực nghiệm $T(n_2)/T(n_1)$ | Tỷ lệ lý thuyết $(n_2/n_1)^3$ | Nhận xét |
|---|---:|---:|---:|---|
| `a^k b^k` (không mơ hồ) | `30 → 60` | `7.44×` | `8.00×` | Khớp sát bậc $O(n^3)$ (bảng DP thưa, vòng lặp ngoài `length/start/split` chi phối) |
| Biểu thức số học (22 luật) | `29 → 59` | `6.74×` | `8.42×` | Nhờ chỉ mục `CNFRuleIndex` tra cứu $O(1)$, thời gian gần tương đương `a^k b^k` dù số luật gấp 4.4× |
| Rejected sai cấu trúc | `30 → 60` | `7.70×` | `8.00×` | CYK vẫn duyệt đủ toàn bảng tam giác trước khi kết luận `Rejected` |
| **Mơ hồ dày `S -> SS \| a`** | **`25 → 50`** | **`10.73×`** | **`8.00×`** | **Tỷ lệ tăng thời gian quan sát được cao hơn đường chuẩn $O(n^3)$.** Kết quả này chưa đủ để khẳng định bậc tiệm cận từ một cặp điểm đo đơn lẻ, nhưng nhất quán với nút thắt cổ chai ở bước khử trùng trace (Mục 5) |

---

#### 5. Phân tích Bottleneck, Giới hạn & Rủi ro Input Lớn

1. **Bottleneck số 1 — Lưu và khử trùng trace trong văn phạm mơ hồ dày (Phát hiện thực nghiệm quan trọng):**
   - Tại $n = 50$, `S -> S S | a` chỉ có `2` luật nhưng chậm hơn `a^k b^k` (`5` luật) tới **10.0×** (`143.33 ms` so với `14.26 ms`) và đỉnh cấp phát bộ nhớ Python theo `tracemalloc` cao gấp **14.7×** (`4,548 KB` với `20,875` đối tượng `CYKTraceEntry` so với `309 KB` với `99` trace).
   - Nguyên nhân trực tiếp tại `app/algorithms/cyk/core.py` (dòng 126): `if entry not in entries: entries.append(entry)` thực hiện tìm kiếm tuyến tính $O(\ell)$ trên danh sách `list` cho mỗi ô có tối đa $\ell - 1$ điểm chia, làm chi phí khử trùng lý thuyết trên grammar mơ hồ dày có thể lên đến $O(n^4)$ và bộ nhớ lưu trace đạt $O(n^3)$ thay vì $O(n^2)$.
   - *Hướng tối ưu tương lai:* Dùng `set` song song hoặc lưu `dict` theo khóa `(split, left_var, right_var)` để đưa khử trùng về $O(1)$.
2. **Bottleneck số 2 — Bùng nổ tổ hợp ở bước khử $\varepsilon$-production:**
   - Một luật có $k$ biến nullable liên tiếp sinh tối đa $2^k - 1$ biến thể (hàm mũ $O(2^k)$). Hệ thống hiện đã đặt rào chắn an toàn web ở T21A (`ngân sách 4.096 tổ hợp epsilon ước lượng`, `tối đa 2.000 luật/bước CNF`).
3. **Giới hạn cú pháp & trình diễn web:**
   - Parser chỉ hỗ trợ biến bắt đầu bằng chữ in hoa, từ khóa đa ký tự chuẩn (`id`, `num`) và bộ toán tử cơ bản (`+`, `-`, `*`, `/`, `(`, `)`).
   - Với grammar mơ hồ, giao diện chỉ hiển thị **1 cây phân tích cú pháp đại diện** (kèm thông báo tổng số cây dẫn xuất bị chặn trần ở `1.000` trong `explanation.py` để tránh tràn số Catalan).
   - Rào chắn web (T21A): tối đa **`60` token** cho CYK và `n³ × |P_CNF| ≤ 5.000.000` để bảo đảm trình duyệt không bị đơ khi render bảng tam giác $\frac{60 \times 61}{2} = 1.830$ ô.

---

## 9. Đối chứng JFLAP

JFLAP là công cụ kiểm chứng độc lập, không là thành phần bắt buộc của Docker image. Phân biệt kết quả GUI, Java headless và bảng tham chiếu ghi sẵn; không cộng lại các chuỗi trùng. [REF04](danh-muc-tai-lieu-tham-khao.md#ref04), [REF12](danh-muc-tai-lieu-tham-khao.md#ref12), [REF13](danh-muc-tai-lieu-tham-khao.md#ref13).

| TV | Nội dung có căn cứ | Minh chứng |
|---|---|---|
| TV1 | T15: đối chiếu CNF trên văn phạm S→aSb hoặc ab, số biến/luật khớp theo đổi tên. | [T15 - TV1](tai-lieu-goc.md#source-15) §6; [ảnh](../contributions/TV1/evidence/T15/04-jflap-cnf.png) |
| TV2 | T16: 5/5 chuỗi trên CNF kinh điển. | [T16 - TV2](tai-lieu-goc.md#source-16) §8; [ảnh](../contributions/TV2/evidence/T16/t16-jflap-result.png) |
| TV3 | T23: 20/20 kết quả tham chiếu; benchmark không gọi JFLAP.jar; 3/3 ca Java lấy từ T21. | [T23 - TV3](tai-lieu-goc.md#source-25) §6; [Minh chứng tham chiếu T21](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png). Không xác nhận chạy trực tiếp độc lập. |
| TV4 | T21A: GUI aabb/aab; Java aabb/aab/ε. | [T21A - TV4](tai-lieu-goc.md#source-21) §7; [ảnh](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png), [JSON](../contributions/TV4/evidence/T21/jflap/verification.json) |
| TV5 | T24: 6→3 biến, 3→2 terminal, 7→4 luật; 6/6 chuỗi đối chứng T07/CYK; không mutation. | [Ghi chú](../contributions/TV5/evidence/T24/jflap-verification.md), [JSON](../contributions/TV5/evidence/T24/jflap-comparison.json) |

TV5 kiểm chứng văn phạm `S -> AB | a; A -> a; B -> b; C -> c; D -> D; E -> DE`. JFLAP loại unit trước useless, T07 chạy trực tiếp trên grammar gốc, cùng kết quả S→AB hoặc a, A→a, B→b. Chuỗi a, ab chấp nhận; b, ba, c, aa từ chối; cấu trúc và membership trùng khớp. 5 ảnh và 3 file bổ trợ đã được kiểm tra local. Kết quả này chỉ áp dụng ví dụ đã chạy.

## 10. Hạn chế và định hướng biên tập

- Parser hỗ trợ tập cú pháp đã quy định, không phải mọi ký hiệu có thể xuất hiện trong CFG tổng quát.
- Bước epsilon có thể làm tăng số luật theo 2^k; trace snapshot làm tăng bộ nhớ; CYK có thể tốn thêm chi phí truy vết ở grammar mơ hồ.
- T18 chọn cây theo backpointer; không liệt kê toàn bộ cây. Giới hạn web và timeout được đặt nhằm hỗ trợ demo.
- Benchmark là phép đo trên máy xác định, không là bảo đảm hiệu năng production.
- CI build image không đồng nghĩa kiểm thử Runner trong container.
- Nguồn hoặc minh chứng chưa được xác nhận được giữ trong checklist; không viết thay nội dung của TV khác.

Nguồn: [T03 - TV5](tai-lieu-goc.md#source-03), [T04 - TV2](tai-lieu-goc.md#source-04), [T12 - TV2](tai-lieu-goc.md#source-12), [T16 - TV2](tai-lieu-goc.md#source-16), [T18 - TV4](tai-lieu-goc.md#source-18), [T21A - TV4](tai-lieu-goc.md#source-21), [T21B - TV1](tai-lieu-goc.md#source-23), [T22 - TV5](tai-lieu-goc.md#source-24), [T23 - TV3](tai-lieu-goc.md#source-25).

## 11. Ánh xạ trích dẫn và bàn giao

Mã trong đoạn nguồn trích giữ nguyên theo task, không được dùng như số tài liệu toàn bài. Khi TV4 biên tập, thay mã cục bộ theo bảng dưới và chỉ gắn nguồn đã thực sự xác nhận. Danh mục tổng dùng REF01–REF14.

| Task | Mã cục bộ / nguồn gốc | Mã tổng |
|---|---|---|
| T04 | [1] Sipser, [2] Hopcroft, [3] slide | [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03) |
| T05, T09 | [1] Sipser, [2] Hopcroft, [3] slide, [4] Pytest | [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF03](danh-muc-tai-lieu-tham-khao.md#ref03), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08) |
| T12 | [1] Sipser, [2] Hopcroft, [3] Pytest, [4] Python | [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF07](danh-muc-tai-lieu-tham-khao.md#ref07) |
| T16 | [1] Sipser, [2] Hopcroft, [3] Earley, [4] Rodger–Finley, [5] Pytest, [6] nội bộ | [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF11](danh-muc-tai-lieu-tham-khao.md#ref11), [REF12](danh-muc-tai-lieu-tham-khao.md#ref12), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF14](danh-muc-tai-lieu-tham-khao.md#ref14) |
| T07 | 1 Hopcroft, 2 Sipser, 3 collections, 4 dataclasses, 5 pytest, 6 nội bộ | [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF07](danh-muc-tai-lieu-tham-khao.md#ref07), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF14](danh-muc-tai-lieu-tham-khao.md#ref14) |
| T03 | Python dataclasses/enum/json, Pytest, T02 | [REF07](danh-muc-tai-lieu-tham-khao.md#ref07), [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF14](danh-muc-tai-lieu-tham-khao.md#ref14) |
| T18, T19, T20 | Slide / Sipser / đặc tả nội bộ | [REF03](danh-muc-tai-lieu-tham-khao.md#ref03), [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF14](danh-muc-tai-lieu-tham-khao.md#ref14) |
| T22 | Pytest, parametrization, Node, subprocess, ElementTree, venv, hash seed | [REF08](danh-muc-tai-lieu-tham-khao.md#ref08), [REF09](danh-muc-tai-lieu-tham-khao.md#ref09), [REF07](danh-muc-tai-lieu-tham-khao.md#ref07) |
| T24 | Sách lý thuyết, JFLAP tutorial/software và nội bộ | [REF01](danh-muc-tai-lieu-tham-khao.md#ref01), [REF02](danh-muc-tai-lieu-tham-khao.md#ref02), [REF04](danh-muc-tai-lieu-tham-khao.md#ref04), [REF13](danh-muc-tai-lieu-tham-khao.md#ref13), [REF14](danh-muc-tai-lieu-tham-khao.md#ref14) |

Các file nguồn và PR gốc: [bảng truy xuất](doi-chieu-task-branch-pr.md). Kịch bản demo 9 phút dùng riêng từ [T21A-DEMO - TV4](tai-lieu-goc.md#source-22), không sao chép lại vào lý thuyết. Danh mục và trạng thái xác nhận: [danh-muc-tai-lieu-tham-khao.md](danh-muc-tai-lieu-tham-khao.md). Công việc còn thiếu: [checklist-noi-dung-minh-chung.md](checklist-noi-dung-minh-chung.md).

Bản tổng hợp giữ nguyên các phần chi tiết được chọn và không thay thế bản ghép toàn bộ. Các số liệu, câu chữ hoặc metadata có nghi vấn được ghi lại để TV4/chủ phần xử lý. Chưa nhận xác nhận nguồn mới từ TV1–TV4. TV3 đã được ghi nhận nguồn đối chứng JFLAP tham chiếu T21 trong T23; không khẳng định TV3 trực tiếp chạy JFLAP.
