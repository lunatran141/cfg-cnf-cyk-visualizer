# T14 - Thuật toán CYK hoàn chỉnh

## 1. Thông tin task

- Mã task: T14
- Thành viên: TV1
- Nhánh: `feature/T14-cyk-core`
- Đầu ra: `runCYK` hoàn chỉnh, bảng DP và trace/backpointer
- Task tiền nhiệm: T11 (rule index), T13 (bảng và hàng cơ sở)

## 2. Thuật toán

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

## 3. Trace và văn phạm mơ hồ

Mỗi binary trace lưu biến, cặp biến vế phải, `start`, `length`, `split` và
hai biến con. Một khóa `(start, length, variable)` giữ danh sách backpointer
nên không làm mất nhiều cách sinh của văn phạm mơ hồ. Khi xuất JSON, entry
được sắp xếp để kết quả xác định 100%.

## 4. Tokenizer và token không có producer

`run_cyk_word(grammar, word)` gọi:

```python
tokenize_word(word, terminals=grammar.terminals)
```

nhằm hỗ trợ terminal nhiều ký tự như `id`, `num` và toán tử. Kết quả phân
biệt `unknown_tokens`, `tokens_not_in_grammar` và
`tokens_without_producer` để T17 giải thích Rejected chính xác.

## 5. Độ phức tạp

Có `O(n²)` ô và `O(n³)` bộ `(length, start, split)`. Nhờ `pairIndex`, tra
một cặp `(B, C)` có chi phí trung bình `O(1)`. Nếu `m` là số biến tối đa
trong một ô và `k` là số producer tối đa của một cặp, thời gian là
`O(n³ · m² · k)`. Bộ nhớ bảng là `O(n² · |V|)` trong trường hợp xấu nhất,
cộng thêm bộ nhớ trace/backpointer.

## 6. Trường hợp kiểm thử

- Accepted và Rejected với grammar CYK kinh điển.
- Chuỗi rỗng, độ dài 1, terminal lạ và terminal đã khai báo nhưng thiếu luật.
- Văn phạm mơ hồ với nhiều split/backpointer.
- `start > 0` để chứng minh split là độ dài tương đối.
- Terminal nhiều ký tự qua tokenizer dùng chung.
- Grammar chưa CNF và grammar sai kiểu.
- Chuỗi dài, tính bất biến và JSON xác định.
- Luồng tích hợp `CFG -> CNF -> CYK` với chuỗi đúng và sai.

## 7. File thay đổi

- `app/algorithms/cyk/core.py`
- `app/algorithms/cyk/initialization.py`
- `app/algorithms/cyk/__init__.py`
- `tests/test_cyk_core.py`
- `docs/contributions/TV1/T13-cyk-init.md`
- `docs/contributions/TV1/T14-cyk-core.md`

## 8. Minh chứng

- [x] Test riêng T14: **27 passed**.
- [x] Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.
- [ ] Pull request đã merge.
- [ ] GitHub Actions xanh.

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T14/`.

### Test riêng T14

![27 test T14 chạy thành công](evidence/T14/01-t14-tests-passed.png)

### Toàn bộ test dự án

![816 test của dự án chạy thành công](evidence/T14/02-all-tests-passed.png)

### Bảng CYK thực tế cho chuỗi baaba

![Bảng CYK và kết quả Accepted của baaba](evidence/T14/03-cyk-baaba-table.png)
