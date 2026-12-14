# T23 - Thực Nghiệm Đo Số Luật, Thời Gian, Bộ Nhớ, Đối Chứng JFLAP & Tổng Hợp Kiểm Thử

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T23 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Hạng mục | Thực nghiệm & Đánh giá |
| Nhánh GitHub | `feature/T23-thuc-nghiem` |
| Script tái lập | [`scripts/benchmark_t23.py`](../../../scripts/benchmark_t23.py) |
| Dữ liệu gốc & Biểu đồ | [`evidence/T23/t23_raw_data.json`](evidence/T23/t23_raw_data.json), [`t23_cnf_results.csv`](evidence/T23/t23_cnf_results.csv), [`t23_cyk_results.csv`](evidence/T23/t23_cyk_results.csv), 3 biểu đồ `.svg` |
| Trạng thái | Hoàn thành (100%) |

---

## 2. Cấu hình môi trường & Phương pháp đo

Toàn bộ số liệu trong báo cáo được sinh trực tiếp từ lệnh:
```powershell
.\.venv\Scripts\python.exe scripts/benchmark_t23.py
```

| Thông số môi trường | Giá trị thực tế |
|---|---|
| Hệ điều hành | `Windows-11-10.0.26300-SP0` |
| CPU | `16` luồng logic (x86_64) |
| RAM vật lý | `7.77 GB` |
| Python | `CPython 3.12.10` (`.venv`) |
| Java (đối chứng JFLAP) | `OpenJDK 17.0.17 (Temurin-17.0.17+10)` |
| Đồng hồ đo thời gian | `time.perf_counter()` (đơn vị `ms`) |
| Đo đỉnh bộ nhớ | `tracemalloc.get_traced_memory()` — chỉ đo đỉnh cấp phát bộ nhớ đối tượng Python trong khối đo (đơn vị `KB`), không phải tổng RAM của tiến trình OS hay container |
| Phương pháp giảm nhiễu | Chuyển đổi CNF: `warmup = 3`, lặp `runs = 15` (lấy `median`, kèm `min`/`max`/`stdev`); CYK: `warmup = 2`, lặp `runs = 9` |

---

## 3. Thực nghiệm 1: Chuyển đổi CFG $\to$ CNF (Số luật, Thời gian, Bộ nhớ)

### 3.1. Bảng số liệu đo trên 6 văn phạm đại diện

| Mã | Văn phạm CFG | `\|V\|` trước $\to$ sau | `\|P\|` trước $\to$ sau | Hệ số phình luật | Start sau CNF | Đạt `validateCNF` | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---|---|---:|---:|---:|:---:|:---:|---:|---:|
| `G1` | `S -> a S b \| a b` | `1 → 4` | `2 → 5` | `×2.50` | `S` | Có | `0.2113` | `17.40` |
| `G2` | `S -> a S b \| ε` (Hopcroft `S0`) | `1 → 6` | `2 → 9` | `×4.50` | `S0` | Có | `0.3123` | `29.09` |
| `G3` | Tổng hợp 5 bước (`ε` + unit + useless + dài) | `5 → 5` | `8 → 8` | `×1.00` | `S` | Có | `0.3939` | `33.01` |
| `G4` | Biểu thức số học (`+`, `*`, `()`, `id`, `num`) | `3 → 13` | `7 → 22` | `×3.14` | `E` | Có | `0.5208` | `57.06` |
| `G5` | Ngoặc cân bằng Dyck mơ hồ (`(S) \| SS \| ε`) | `1 → 6` | `3 → 11` | `×3.67` | `S0` | Có | `0.3562` | `33.68` |
| `G6` | Bùng nổ `ε` (4 biến nullable: `S -> ABCD \| x`) | `5 → 11` | `10 → 27` | `×2.70` | `S` | Có | `0.6713` | `71.27` |

![So sánh số luật sinh trước và sau chuẩn hóa CNF](evidence/T23/01-cnf-rule-growth.svg)

### 3.2. Nhận xét về chuyển đổi CNF
- Tất cả 6/6 văn phạm đều chuyển đổi trong dưới `0.70 ms`, đỉnh cấp phát bộ nhớ Python theo `tracemalloc` `< 72 KB` và vượt qua 100% `validateCNF`.
- Hệ số phình số luật phổ biến nằm trong khoảng **2.5× đến 4.5×** do 2 nguyên nhân chính: (i) thêm biến trung gian cho terminal và nhị phân hóa luật dài (`G1`, `G4`), và (ii) khử tổ hợp biến nullable (`G2`, `G5`, `G6`, trong đó một luật có $k$ biến nullable sinh tối đa $2^k - 1$ biến thể).
- Riêng `G3` có hệ số `×1.00` vì bước loại bỏ ký hiệu vô ích (`U -> z`) và unit production bù trừ phần luật mới sinh khi nhị phân hóa.

---

## 4. Thực nghiệm 2: Hiệu năng CYK theo độ dài chuỗi $n$ & So sánh lý thuyết

### 4.1. Bảng số liệu CYK chi tiết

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

### 4.2. Biểu đồ thời gian và đỉnh bộ nhớ

![Thời gian thực thi CYK theo độ dài chuỗi n](evidence/T23/02-cyk-time-vs-n.svg)

![Đỉnh bộ nhớ CYK theo độ dài chuỗi n](evidence/T23/03-cyk-memory-vs-n.svg)

### 4.3. Đối chiếu tỷ lệ tăng trưởng thực nghiệm với độ phức tạp lý thuyết $O(n^3)$

| Kịch bản | Cặp $(n_1 \to n_2)$ | Tỷ lệ thực nghiệm $T(n_2)/T(n_1)$ | Tỷ lệ lý thuyết $(n_2/n_1)^3$ | Nhận xét |
|---|---:|---:|---:|---|
| `a^k b^k` (không mơ hồ) | `30 → 60` | `7.44×` | `8.00×` | Khớp sát bậc $O(n^3)$ (bảng DP thưa, vòng lặp ngoài `length/start/split` chi phối) |
| Biểu thức số học (22 luật) | `29 → 59` | `6.74×` | `8.42×` | Nhờ chỉ mục `CNFRuleIndex` tra cứu $O(1)$, thời gian gần tương đương `a^k b^k` dù số luật gấp 4.4× |
| Rejected sai cấu trúc | `30 → 60` | `7.70×` | `8.00×` | CYK vẫn duyệt đủ toàn bảng tam giác trước khi kết luận `Rejected` |
| **Mơ hồ dày `S -> SS \| a`** | **`25 → 50`** | **`10.73×`** | **`8.00×`** | **Tỷ lệ tăng thời gian quan sát được cao hơn đường chuẩn $O(n^3)$.** Kết quả này chưa đủ để khẳng định bậc tiệm cận từ một cặp điểm đo đơn lẻ, nhưng nhất quán với nút thắt cổ chai ở bước khử trùng trace (Mục 5) |

---

## 5. Phân tích Bottleneck, Giới hạn & Rủi ro Input Lớn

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

## 6. Đối chứng JFLAP 7.1 trên 2 CFG đại diện

### 6.1. CFG 1 — `S -> a S b | a b` (File JFLAP: `docs/contributions/TV1/evidence/T15/jflap/t15-source.jff`)
- **So sánh CNF:**
  - Ứng dụng: `4` biến (`S, B1, T_A, T_B`), `5` luật (`S -> T_A B1 | T_A T_B`, `B1 -> S T_B`, `T_A -> a`, `T_B -> b`).
  - JFLAP 7.1: `4` biến (`S, D(1), B(a), B(b)`), `5` luật (`S -> B(a) D(1) | B(a) B(b)`, `D(1) -> S B(b)`, `B(a) -> a`, `B(b) -> b`).
  - **Kết luận CNF:** Đẳng cấu 1–1 hoàn toàn; chỉ khác quy ước đặt tên biến phụ (`T_A/B1` vs `B(a)/D(1)`).
- **Đối chứng 10 chuỗi Accepted / Rejected + Parse Tree:**

| STT | Chuỗi $w$ | JFLAP 7.1 | Ứng dụng (CYK) | Khớp | Parse Tree Yield |
|---:|---|:---:|:---:|:---:|---|
| 1 | `ab` | Accepted | Accepted | Khớp | `ab` |
| 2 | `aabb` | Accepted | Accepted | Khớp | `aabb` |
| 3 | `aaabbb` | Accepted | Accepted | Khớp | `aaabbb` |
| 4 | `aaaabbbb` | Accepted | Accepted | Khớp | `aaaabbbb` |
| 5 | `ε` | Rejected | Rejected | Khớp | — |
| 6 | `a` | Rejected | Rejected | Khớp | — |
| 7 | `aab` | Rejected | Rejected | Khớp | — |
| 8 | `abb` | Rejected | Rejected | Khớp | — |
| 9 | `abab` | Rejected | Rejected | Khớp | — |
| 10 | `ba` | Rejected | Rejected | Khớp | — |

### 6.2. CFG 2 — CYK kinh điển (`S -> AB | BC; A -> BA | a; B -> CC | b; C -> AB | a`, File JFLAP: `docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff`)
- **So sánh CNF:** Văn phạm đã ở sẵn dạng chuẩn CNF (`4` biến, `8` luật); cả JFLAP và ứng dụng đều giữ nguyên 100%.
- **Đối chứng 10 chuỗi Accepted / Rejected + Parse Tree:**

| STT | Chuỗi $w$ | JFLAP 7.1 | Ứng dụng (CYK) | Khớp | Parse Tree Yield |
|---:|---|:---:|:---:|:---:|---|
| 1 | `baaba` | Accepted | Accepted | Khớp | `baaba` |
| 2 | `bab` | Accepted | Accepted | Khớp | `bab` |
| 3 | `ab` | Accepted | Accepted | Khớp | `ab` |
| 4 | `ba` | Accepted | Accepted | Khớp | `ba` |
| 5 | `bbab` | Accepted | Accepted | Khớp | `bbab` |
| 6 | `a` | Rejected | Rejected | Khớp | — |
| 7 | `b` | Rejected | Rejected | Khớp | — |
| 8 | `aba` | Rejected | Rejected | Khớp | — |
| 9 | `baba` | Rejected | Rejected | Khớp | — |
| 10 | `bbbbb` | Rejected | Rejected | Khớp | — |

- **Bổ sung đối chứng JFLAP headless thực thi trực tiếp bằng Java (T21 — `S -> a S b | ε`):** File [`docs/contributions/TV4/evidence/T21/jflap/verification.json`](../TV4/evidence/T21/jflap/verification.json) xác nhận chạy trực tiếp `JFLAP7.1.jar` BruteParser khớp `3/3` chuỗi (`aabb` Accepted, `aab` Rejected, `ε` Accepted).
- **Kết luận đối chứng JFLAP:** Ứng dụng khớp **20/20** kết quả tham chiếu được kiểm tra trên 2 tệp grammar JFLAP (`t15-source.jff`, `t16-cyk-classic.jff`), khớp cấu trúc CNF đẳng cấu 1–1 với ảnh/kết quả JFLAP 7.1 của T15 và mọi chuỗi `Accepted` đều dựng được Parse Tree có `terminal_yield()` trùng khít chuỗi gốc; ngoài ra, **3/3** trường hợp của T21 đã được chạy xác thực trực tiếp bằng JFLAP 7.1 ở chế độ headless. *(Lưu ý: `scripts/benchmark_t23.py` kiểm tra tự động 20 chuỗi theo bảng tham chiếu đã ghi sẵn, không trực tiếp gọi `JFLAP.jar` trong lúc chạy benchmark).*

---

## 7. Tổng hợp dữ liệu kiểm thử từ các task kiểm thử (T05, T09, T15, T16, T21, T22)

> **Phân biệt nguồn số liệu:** Các số liệu benchmark CNF/CYK (Mục 3–4) được đo trực tiếp bằng `scripts/benchmark_t23.py` trên máy thực nghiệm; các số liệu kiểm thử membership CFG vs CNF, idempotence, validator và test runner dưới đây được **tổng hợp nguyên trạng** từ báo cáo bàn giao của các task kiểm thử (T05, T09, T15, T16, T21, T22), không yêu cầu các thành viên chạy lại.

| Hạng mục kiểm chứng | Nguồn dữ liệu | Quy mô kiểm thử | Kết quả tổng hợp |
|---|---|---|---|
| **Parser & Khử $\varepsilon$** | `T05` (`TV2`) | `80` test (`test_parser_epsilon.py`) + `52` test (`test_remove_epsilon.py`) | **100% PASS** |
| **CNF Validator (9 mã vi phạm Hopcroft)** | `T09` (`TV2`) | `53` test (`test_validate_cnf.py`) | **53/53 PASS (100%)** |
| **Pipeline CFG $\to$ CNF & Idempotence** | `T15` (`TV1`) | `28` test tích hợp (`test_cnf_pipeline_integration.py`), chạy lặp lần 2 trên output CNF + kiểm tra mọi chuỗi $\{a,b\}$ độ dài `0..6` | **28/28 PASS (100%)** |
| **Membership trước/sau CNF (CFG vs CNF)** | `T16` (`TV2`) | Earley oracle độc lập so sánh `75` cặp chuỗi trên `8` CFG + vét cạn **`381` phép so sánh 3 chiều** (toán học – Earley CFG – CYK CNF) độ dài `0..6` | **75/75 (100%)** & **381/381 (100%)** |
| **Tích hợp toàn luồng, Docker & CI** | `T21A/B` (`TV4`, `TV1`) | `44` test tích hợp API + `8` test JS request/timeout + Docker healthy + GitHub Actions CI | **100% PASS** |
| **Unified Test Runner & Determinism** | `T22` (`TV5`) | `25` ca test matrix + `5` ca determinism/immutability + `25` ca runner (`repeat=3`, clean venv) | **871/871 Python + 26/26 JS PASS (100%)** |

---

## 8. Kết luận & Bàn giao cho T24

- **Nguồn số liệu rõ ràng:** Các số liệu benchmark CNF/CYK (Mục 3–4) được tạo trực tiếp bởi `scripts/benchmark_t23.py`; số liệu kiểm thử membership, idempotence, validator và runner (Mục 7) được tổng hợp từ các task kiểm thử T05–T22; phần đối chứng JFLAP gồm 20 chuỗi tham chiếu trên 2 tệp `.jff` kết hợp với 3 chuỗi đã chạy JFLAP 7.1 headless ở T21.
- Đã hoàn tất đầy đủ 7 mục checklist của T23 kèm bộ kiểm thử tự động cho chính script thực nghiệm tại [`tests/test_t23_benchmark.py`](../../../tests/test_t23_benchmark.py).
- Toàn bộ dữ liệu gốc (`.json`, `.csv`), biểu đồ (`.svg`) và script tái lập (`scripts/benchmark_t23.py`) đã được lưu trữ đầy đủ để **T24** kiểm tra minh chứng cá nhân của 5 thành viên và đưa vào báo cáo cuối kỳ.

### Ảnh minh chứng chạy thực nghiệm
![Chạy script thực nghiệm benchmark_t23.py](evidence/T23/04-benchmark-run.png)
