# T11 - Lập chỉ mục luật CNF cho thuật toán CYK

## 1. Thông tin task

- Mã task: T11
- Thành viên phụ trách: TV1
- Nhánh: `feature/T11-cnf-rule-index`
- Đầu ra: `buildCNFIndex`, kiểm thử chỉ mục và tài liệu mô tả

## 2. Mục tiêu

Thuật toán CYK phải tra cứu nhiều lần hai loại luật CNF:

- `A -> a`: biến nào sinh ra terminal `a`.
- `A -> B C`: biến nào sinh ra cặp biến `(B, C)`.

Nếu mỗi lần tra cứu đều duyệt toàn bộ tập luật `P`, chi phí của vòng lặp CYK
sẽ tăng không cần thiết. T11 duyệt tập luật một lần để tạo hai bảng băm tra cứu
ngược, sau đó T13 và T14 có thể dùng lại.

## 3. Hợp đồng đầu vào và đầu ra

### Đầu vào

Một đối tượng `Grammar` đã đạt CNF theo `validateCNF` của T09. Các dạng luật
được chấp nhận là:

- `A -> a`.
- `A -> B C`.
- Ngoại lệ `S -> ε` khi thỏa điều kiện CNF.

Grammar sai CNF bị từ chối bằng `ValueError` kèm mã vi phạm. Đầu vào không
phải `Grammar` bị từ chối bằng `TypeError`.

### Đầu ra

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

## 4. Ví dụ

Với grammar:

```text
S -> A B
X -> A B
A -> a
B -> b
```

Kết quả:

```python
terminal_index = {
    "a": {"A"},
    "b": {"B"},
}

pair_index = {
    ("A", "B"): {"S", "X"},
}
```

CYK có thể lấy hàng cơ sở bằng `terminal_index[token]` và tìm biến cha bằng
`pair_index[(left_variable, right_variable)]`.

## 5. Pseudocode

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

## 6. Độ phức tạp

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

## 7. File thay đổi

- `app/algorithms/cyk/rule_index.py`: mô hình `CNFRuleIndex` và hàm tạo chỉ mục.
- `app/algorithms/cyk/__init__.py`: export API cho các task CYK tiếp theo.
- `tests/test_cnf_rule_index.py`: unit test của T11.
- `docs/contributions/TV1/T11-cnf-rule-index.md`: tài liệu task.

## 8. Kiểm thử

Bộ test kiểm tra:

1. Lập chỉ mục terminal.
2. Một cặp biến có nhiều biến cha.
3. Terminal/cặp không tồn tại trả tập rỗng.
4. Kết quả tra cứu không làm lộ `set` nội bộ.
5. Grammar rỗng.
6. Grammar đầu vào không bị thay đổi.
7. Unit production và RHS dài bị từ chối kèm mã lỗi T09.
8. Ngoại lệ `S -> ε` không được lập chỉ mục.
9. Terminal nhiều ký tự như `id`.
10. Luật trùng không tạo phần tử trùng.
11. Kết quả `to_dict` xác định và tương thích JSON.
12. Kiểu đầu vào sai bị từ chối.
13. Alias `buildCNFIndex` tương thích với tên đầu ra trong bảng phân công.
14. Alias `terminalIndex` và `pairIndex` tương thích với cách gọi trong Sheet.
15. Tích hợp thực tế từ parser qua toàn bộ pipeline T04–T09 đến T11.
16. Nhiều biến cùng sinh một terminal.
17. Grammar có đồng thời `S0 -> ε`, luật terminal và luật nhị phân.
18. Kết quả tra cứu cặp biến không làm lộ `set` nội bộ.
19. Nhiều mã vi phạm CNF được báo cùng lúc.

Chạy test riêng:

```powershell
pytest tests/test_cnf_rule_index.py -q
```

Chạy toàn bộ dự án:

```powershell
pytest -q
```

## 9. Liên hệ với các task tiếp theo

- T13 dùng `terminal_index` để khởi tạo hàng cơ sở của bảng CYK.
- T14 dùng `pair_index` trong vòng lặp `length/start/split` để tìm các biến cha.
- T11 không tạo bảng DP, không kết luận Accepted/Rejected và không dựng parse tree.

## 10. Hạn chế

- Chỉ mục chỉ được tạo khi toàn bộ grammar đạt CNF.
- `S -> ε` được validator chấp nhận nhưng không nằm trong hai chỉ mục; phần xử
  lý chuỗi rỗng thuộc bước CYK sau này.
- Hiệu năng tra cứu `O(1)` là độ phức tạp trung bình của bảng băm Python.

## 11. Kết quả thực tế

- Test riêng T11: `24 passed`.
- Toàn bộ dự án tại lần kiểm chứng lại: `816 passed`.
- `git diff --check`: đạt, không có lỗi whitespace.
- Không phát hiện regression ở các module T01–T10.

## 12. Minh chứng

Ảnh minh chứng được lưu trong `docs/contributions/TV1/evidence/T11/`:

- `01-t11-tests-passed.png`: kết quả chạy test riêng T11.
- `02-all-tests-passed.png`: kết quả chạy toàn bộ test dự án.
- `03-pr-merged.png`: bổ sung sau khi Pull Request được merge.
- `04-github-actions-passed.png`: bổ sung sau khi GitHub Actions chạy xanh.

Hai ảnh PR và CI chỉ được thêm sau khi có kết quả thật trên GitHub.

### Test riêng T11

![T11 - 24 test passed](evidence/T11/01-t11-tests-passed.png)

### Toàn bộ test dự án

![Toàn bộ dự án - 816 test passed](evidence/T11/02-all-tests-passed.png)
