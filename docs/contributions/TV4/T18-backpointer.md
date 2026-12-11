# T18 — Backpointer và dựng parse tree

## 1. Thông tin nhiệm vụ

- Thành viên: TV4 — Vân.
- Nhánh: `feature/T18-backpointer`.
- Đầu ra: `buildParseTree`.
- Mục tiêu: dựng một cây dẫn xuất từ kết quả và backpointer của thuật toán CYK.

## 2. Các file thực hiện

| File | Nội dung |
| --- | --- |
| `app/algorithms/cyk/parse_tree.py` | Cấu trúc nút và thuật toán dựng cây |
| `app/algorithms/cyk/__init__.py` | Xuất các thành phần T18 qua package CYK |
| `tests/test_parse_tree.py` | Kiểm thử cấu trúc cây và các trường hợp đặc biệt |
| `docs/contributions/TV4/T18-backpointer.md` | Tài liệu bàn giao |

## 3. Dữ liệu đầu vào và backpointer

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

## 4. Quy ước chỉ số theo slide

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

## 5. Cấu trúc cây

`ParseTreeNode` gồm:

- `symbol`: ký hiệu của nút.
- `children`: danh sách con theo thứ tự trái sang phải.

Các thành phần hỗ trợ:

- `is_leaf`: kiểm tra nút không có con.
- `to_dict()`: chuyển cây thành dữ liệu tương thích JSON.
- `terminal_yield()`: đọc các lá từ trái sang phải, bỏ lá epsilon.

Ví dụ grammar:

    S → A B
    A → a
    B → b

Cây có gốc `S`, hai con lần lượt là `A`, `B`;
`A` có lá `a`, `B` có lá `b`.

Kết quả `terminal_yield()` là `["a", "b"]`.

## 6. Thuật toán buildParseTree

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

## 7. Xử lý grammar mơ hồ

T18 chọn một cây nhất quán.

`CYKResult.traces_for()` sắp xếp các backpointer theo thứ tự
xác định. Hàm dựng cây luôn chọn phần tử đầu tiên.

Vì vậy, việc thay đổi thứ tự lưu các backpointer trong danh sách
không làm thay đổi cây được chọn.

Các lựa chọn còn lại vẫn được giữ trong `CYKResult`.
Hàm không liệt kê tất cả cây và không thay đổi kết quả CYK đầu vào.

## 8. Xử lý dữ liệu không hợp lệ

- Đầu vào sai kiểu: phát sinh `TypeError`.
- Chuỗi bị từ chối: trả về `None`.
- Thiếu backpointer hoặc backpointer không hợp lệ:
  phát sinh `ValueError`.

Các kiểm tra gồm:

- Biến phải có trong ô đang truy vết.
- Backpointer phải khớp biến và tọa độ ô.
- Luật terminal phải ứng với đoạn dài 1 và đúng token.
- Luật nhị phân phải có hai biến con khớp vế phải.
- `split` phải là số nguyên, không phải boolean,
  và thỏa `1 <= split < length`.
- Chuỗi lá cuối cùng phải khớp token đầu vào.

## 9. Kiểm thử

File: `tests/test_parse_tree.py`.

Các nhóm trường hợp đã kiểm thử:

| Nhóm | Nội dung |
| --- | --- |
| Cây nhỏ nhất cho chuỗi không rỗng | Grammar `S → a` |
| Thứ tự con | Giữ đúng thứ tự trái sang phải |
| Epsilon | Gốc có một lá `ε`, chuỗi lá trả về rỗng |
| Rejected | Không tạo cây |
| Cây sâu | Dựng cây qua nhiều mức đệ quy |
| Chỉ số đoạn con | Truy vết đoạn có vị trí bắt đầu khác 0 |
| Grammar mơ hồ | Có nhiều điểm chia hợp lệ |
| Tính nhất quán | Đảo thứ tự lưu trace vẫn chọn cùng một cây |
| Không thay đổi đầu vào | Dựng và sửa cây không làm thay đổi CYKResult |
| Ký hiệu bắt đầu | Hỗ trợ ký hiệu bắt đầu khác `S` |
| Dữ liệu lỗi | Sai kiểu, thiếu trace, split không hợp lệ |
| Đầu ra | Alias và dữ liệu JSON |

Kiểm tra cấu trúc cây bao gồm đối chiếu luật sinh
và chuỗi lá, không chỉ kiểm tra trạng thái Accepted.

Lệnh kiểm thử riêng:

    python -m pytest tests/test_parse_tree.py -v -p no:anyio

Kết quả: **22 passed in 0.26s**.

Kiểm tra import qua package:

    python -c "from app.algorithms.cyk import ParseTreeNode, build_parse_tree, buildParseTree; assert buildParseTree is build_parse_tree; print('Import T18 OK')"

Kết quả: **Import T18 OK**.

Lệnh kiểm thử toàn bộ:

    python -m pytest -q -p no:anyio
Kết quả: **713 passed in 1.02s**.

## 10. Phân tích bộ nhớ và thời gian

Gọi:

- `n`: số token của chuỗi không rỗng.
- `h`: chiều cao cây.
- `V`: tập biến.
- `P₂`: tập luật nhị phân.

### Cây đầu ra

Với cây CNF sinh chuỗi gồm `n` token:

- Có `n` lá terminal.
- Có `n` nút biến sử dụng luật terminal.
- Có `n - 1` nút biến sử dụng luật nhị phân.

Tổng số nút là `3n - 1`, nên bộ nhớ cây đầu ra là `O(n)`.

Trường hợp epsilon sử dụng hai nút: ký hiệu bắt đầu và lá `ε`.

Ngăn xếp đệ quy có độ sâu `O(h)`, tối đa `O(n)`.

### Bảng CYK và backpointer

Bảng biến CYK có giới hạn bộ nhớ `O(n² × |V|)`.

Do giữ nhiều backpointer cho cùng một biến và cùng một ô,
số backpointer nhị phân có thể đạt `O(n³ × |P₂|)`
trong trường hợp xấu nhất.

Đây là dữ liệu đã được thuật toán CYK tạo trước khi dựng cây.
T18 đọc lại dữ liệu này và không sao chép toàn bộ bảng.

### Chi phí của cách triển khai hiện tại

Việc tạo các nút của một cây cần `O(n)` thao tác,
chưa tính chọn backpointer và kiểm tra chuỗi lá.

`traces_for()` sắp xếp các lựa chọn. Nếu một nút có `d`
lựa chọn, chi phí sắp xếp có thể là `O(d log d)`,
đồng thời cần dữ liệu tạm để chứa kết quả.

`terminal_yield()` ghép danh sách lá qua các mức đệ quy.
Với cây lệch sâu, thời gian có thể đạt `O(n²)`.

Vì vậy, `O(n)` là giới hạn bộ nhớ của cây đầu ra;
không phải khẳng định toàn bộ chương trình, bao gồm bảng CYK,
backpointer và dữ liệu tạm, chỉ dùng `O(n)` bộ nhớ.

## 11. Phạm vi và bàn giao

- Dựng cây dẫn xuất của văn phạm CNF từ backpointer CYK.
- Với grammar mơ hồ, chọn một cây theo thứ tự xác định.
- Phần hiển thị cây trên giao diện được thực hiện ở nhiệm vụ UI.

Các thành phần bàn giao:

- `ParseTreeNode`.
- `build_parse_tree` và alias `buildParseTree`.
- Xuất các thành phần qua package CYK.
- Bộ kiểm thử cấu trúc cây.
- Phân tích bộ nhớ và tài liệu này.

## 12. Hình ảnh minh chứng

### Kiểm thử riêng T18

Toàn bộ 22 ca kiểm thử dựng cây đều đạt.

![Kết quả kiểm thử T18: 22 passed](evidence/T18/01-t18-tests-22-passed.png)

### Kiểm thử toàn bộ dự án

Toàn bộ 713 ca kiểm thử đều đạt. Kiểm tra import các thành phần
T18 qua package CYK cũng thành công với thông báo `Import T18 OK`.

![Kết quả kiểm thử toàn bộ: 713 passed](evidence/T18/02-all-tests-713-passed.png)

## 13. Nội dung chuẩn bị bảo vệ

### Backpointer dùng để làm gì?

Bảng CYK lưu những biến có thể sinh ra từng đoạn chuỗi.
Backpointer lưu nguồn tạo ra biến đó để truy ngược và dựng cây.

Với luật A → BC, backpointer lưu biến cha A, hai biến con B và C,
luật sinh, tọa độ ô cha và điểm chia split.

T18 sử dụng backpointer do CYK hiện có tạo ra,
không tạo thêm một bảng backpointer riêng.

### Dựng cây như thế nào?

Bắt đầu từ ký hiệu bắt đầu tại đoạn phủ toàn bộ chuỗi.

- Nếu gặp luật A → a: tạo nút A có một lá terminal a.
- Nếu gặp luật A → BC: dựng đệ quy cây con trái và cây con phải,
  rồi ghép vào nút A theo đúng thứ tự.
- Nếu chuỗi bị từ chối: trả về None.
- Nếu chuỗi rỗng được chấp nhận: tạo gốc có một lá ε.

Cuối cùng, kiểm tra các lá đọc từ trái sang phải
có khớp các token đầu vào hay không.

### Quy đổi chỉ số theo slide

Hàm đệ quy dùng đoạn [i, j], đánh số từ 1.
Bảng CYK dùng vị trí bắt đầu từ 0 và độ dài đoạn:

- start = i - 1
- length = j - i + 1

split trong backpointer là độ dài đoạn trái.
Vị trí cắt theo slide là:

- k = i + split - 1
- Đoạn trái: [i, k]
- Đoạn phải: [k + 1, j]

Ví dụ: đoạn [2, 4] có split = 1 thì k = 2.
Hai đoạn con là [2, 2] và [3, 4].

### Xử lý grammar mơ hồ

Một biến trong một ô có thể có nhiều backpointer.

Hàm traces_for() sắp xếp các lựa chọn theo thứ tự xác định.
T18 chọn lựa chọn đầu tiên để dựng một cây nhất quán.

Các backpointer còn lại vẫn được giữ trong kết quả CYK.
Phiên bản hiện tại chưa liệt kê tất cả cây.

### Độ phức tạp

Với chuỗi không rỗng gồm n token:

- Cây CNF có 3n - 1 nút, nên bộ nhớ cây đầu ra là O(n).
- Ngăn xếp đệ quy dùng O(h), với h là chiều cao cây;
  trường hợp xấu nhất là O(n).
- Việc tạo nút cần O(n) thao tác.
- Việc chọn backpointer còn có chi phí sắp xếp các lựa chọn.
- terminal_yield() có thể tốn O(n²) thời gian với cây lệch sâu.

Bảng CYK và backpointer là dữ liệu đã có trước khi dựng cây.
Bảng biến dùng tối đa O(n² × |V|) bộ nhớ;
lưu nhiều backpointer có thể cần O(n³ × |P2|),
với P2 là tập luật nhị phân.
