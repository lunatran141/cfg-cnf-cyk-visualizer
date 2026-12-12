# T15 - Báo cáo kiểm thử tích hợp CFG → CNF

## 1. Thông tin task

- Mã task: T15
- Thành viên: TV1
- Nhánh: `feature/T15-test-cnf`
- Đầu ra: bộ test tích hợp và báo cáo chất lượng pipeline CNF
- File test chính: `tests/test_cnf_pipeline_integration.py`

## 2. Phạm vi kiểm thử

Bộ test chạy liên tục các bước:

1. `removeEpsilon`
2. `removeUnit`
3. `removeUseless`
4. `replaceTerminals`
5. `binarize`
6. `validateCNF`

Sau từng bước, test kiểm tra đúng hậu điều kiện: chỉ start symbol được phép
sinh ε, không còn unit production, không còn ký hiệu vô ích, terminal trong
luật dài đã được thay bằng biến, luật dài đã được nhị phân hóa và kết quả
cuối đạt CNF.

## 3. Trường hợp được bao phủ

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

## 4. Idempotence và bảo toàn ngôn ngữ

Pipeline được chạy lần hai trên output CNF của lần đầu. Test yêu cầu:

- lần hai vẫn `success=True` và `is_cnf=True`;
- không có error;
- output tiếp tục vượt qua `validateCNF`;
- kết quả membership của CYK giống nhau trên tập chuỗi đại diện và toàn bộ
  chuỗi `a/b` có độ dài từ 0 đến 6.

Tên start symbol hoặc biến trung gian có thể được chuẩn hóa lại giữa hai lần,
vì vậy idempotence được đánh giá theo tính hợp lệ và ngôn ngữ, không buộc tên
biến phụ phải giống tuyệt đối.

## 5. Kết quả tự động

- Test riêng T15: **28 passed / 0 failed — Pass rate 100%**.
- Toàn bộ dự án tại lần kiểm chứng lại: **816 passed / 0 failed — Pass rate 100%**.
- Không phát hiện hồi quy trong các task T01–T14.
- `git diff --check`: không có lỗi whitespace.

### Lỗi và khoảng trống

- Không phát hiện lỗi sản phẩm mới trong phạm vi kiểm thử tự động.
- Test hữu hạn không thay thế chứng minh hình thức bảo toàn ngôn ngữ cho mọi
  CFG và mọi độ dài chuỗi.
- Chưa thực hiện benchmark hiệu năng với grammar cực lớn.

## 6. Đối chiếu JFLAP

CFG dùng để đối chiếu:

```text
S → a S b | a b
```

File mở trực tiếp bằng JFLAP:
`docs/contributions/TV1/evidence/T15/jflap/t15-source.jff`.

Kết quả của chương trình (theo chuẩn Hopcroft, không cần tạo `S0` vì văn phạm không sinh `ε`):

```text
Start: S
S   → T_A B1 | T_A T_B
B1  → S T_B
T_A → a
T_B → b
```

Kết quả chuyển sang CNF trên **JFLAP 7.1** (`Convert → Transform Grammar → Do All`):

```text
Start: S
S    → B(a) D(1) | B(a) B(b)
D(1) → S B(b)
B(a) → a
B(b) → b
```

So sánh giữa chương trình và JFLAP 7.1:

- **Điểm giống nhau:** Cùng ký hiệu bắt đầu `S` (không tạo `S0`), cùng **4 biến**, cùng **5 luật sinh** dạng chuẩn `A → BC` hoặc `A → a`, cùng hướng tách nhị phân hóa `S → (a)(S b)`, tương ứng đẳng cấu 1–1 (`S ↔ S`, `T_A ↔ B(a)`, `T_B ↔ B(b)`, `B1 ↔ D(1)`) và bảo toàn ngôn ngữ $\{a^n b^n \mid n \ge 1\}$.
- **Điểm khác nhau:** Chỉ khác quy ước đặt tên biến trung gian (`T_A`, `T_B`, `B1` so với `B(a)`, `B(b)`, `D(1)` của JFLAP).

## 7. Minh chứng

- [x] Test riêng T15 chạy thành công (`28 passed`).
- [x] Toàn bộ test dự án chạy thành công (`816 passed`).
- [x] Đối chiếu trực tiếp bằng JFLAP 7.1.
- [x] Pull request đã merge (PR #27, PR #28).
- [x] GitHub Actions xanh (PR #27, PR #28).

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T15/`.

### Test riêng T15

![Minh chứng test tích hợp CNF chạy thành công](evidence/T15/01-t15-tests-passed.png)

### Toàn bộ test dự án

![Minh chứng toàn bộ test dự án chạy thành công](evidence/T15/02-all-tests-passed.png)

### Output pipeline thực tế

![Pipeline CFG sang CNF thành công](evidence/T15/03-cnf-pipeline-output.png)

### Đối chiếu CNF bằng JFLAP 7.1

![Kết quả chuyển sang CNF trên JFLAP 7.1](evidence/T15/04-jflap-cnf.png)

