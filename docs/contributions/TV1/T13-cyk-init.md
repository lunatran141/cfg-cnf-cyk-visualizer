# T13 - Khởi tạo bảng CYK và cấu trúc trace

## 1. Thông tin task

- Mã task: T13
- Thành viên: TV1
- Nhánh: `feature/T13-cyk-init`
- Đầu ra: bảng DP tam giác, hàng cơ sở và trace model cho CYK

## 2. Nội dung thực hiện

T13 tạo nền tảng để T14 cài đặt ba vòng lặp `length/start/split` của thuật
toán CYK. Phần này chưa kết luận Accepted/Rejected và chưa điền các hàng có
độ dài từ 2 trở lên.

### Cấu trúc bảng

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

### Khởi tạo hàng cơ sở

Hàm `initialize_cyk(grammar, tokens)` tái sử dụng `build_cnf_index()` của T11:

1. Xác thực grammar đạt CNF và tạo `terminal_index`.
2. Tạo bảng tam giác rỗng.
3. Với mỗi token ở vị trí `i`, tra `terminal_index[token]`.
4. Thêm toàn bộ biến tìm được vào `cell(i, 1)`.
5. Tạo trace riêng cho từng biến.

Ví dụ với `A -> a`, `C -> a`, token `a` tạo ô `{A, C}` thay vì chỉ giữ một
biến.

### Trace model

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

## 3. Trường hợp biên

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

## 4. API bàn giao cho T14

```python
result = initialize_cyk(grammar, tokens)
result.table.cell(start, length)
result.rule_index.variables_for_pair(left, right)
result.traces_for(start, length, variable)
```

T14 có thể thêm trực tiếp biến vào `table.cell(start, length)` và thêm
`CYKTraceEntry(source="binary", split=..., left_variable=...,
right_variable=...)` vào trace tương ứng.

## 5. Kiểm thử

Bộ test `tests/test_cyk_initialization.py` bao phủ:

- hình dạng bảng tam giác và hàng cơ sở;
- nhiều biến cùng sinh một terminal;
- trace, token lặp và terminal nhiều ký tự;
- chuỗi rỗng, terminal lạ và grammar sai CNF;
- tính bất biến, tính xác định và tuần tự hóa JSON;
- dữ liệu đầu vào sai kiểu và tọa độ ô ngoài phạm vi.

Kết quả kiểm tra tại thời điểm hoàn thành code:

- Test riêng T13: **23 passed**.
- Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.

## 6. Minh chứng

- [x] Test riêng T13 chạy thành công.
- [x] Toàn bộ test dự án chạy thành công.
- [x] [Pull request #25 đã merge](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/25).
- [x] GitHub Actions của PR #25 đã chạy xanh.

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T13/`.

### Test riêng T13

![23 test T13 đã chạy thành công](evidence/T13/01-t13-tests-passed.png)

### Toàn bộ test dự án

![816 test của dự án đã chạy thành công](evidence/T13/02-all-tests-passed.png)
