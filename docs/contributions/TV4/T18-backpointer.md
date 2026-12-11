# T18 — Backpointer và dựng parse tree

## 1. Thông tin nhiệm vụ

- Thành viên: TV4 — Vân.
- Nhánh triển khai ban đầu: `feature/T18-backpointer`.
- Nhánh sửa bổ sung: `fix/T18-parse-tree-metadata-tests`.
- Đầu ra: `buildParseTree`.
- Mục tiêu: dựng một cây dẫn xuất từ kết quả và backpointer của thuật toán CYK.
- Cập nhật ngày: 11/12/2026.
- Trạng thái: đã hoàn thành phần dựng cây, metadata bàn giao cho T19,
  tích hợp API và kiểm thử tại máy; CI của bản sửa được xác nhận riêng sau khi push.

## 2. Các file thực hiện

| File | Nội dung |
| --- | --- |
| `app/algorithms/cyk/parse_tree.py` | Cấu trúc nút và thuật toán dựng cây |
| `app/algorithms/cyk/__init__.py` | Xuất các thành phần T18 qua package CYK |
| `tests/test_parse_tree.py` | Kiểm thử cấu trúc cây và các trường hợp đặc biệt |
| `tests/test_parse_tree_t19.py` | Metadata, terminal nhiều ký tự, pipeline và API cho T19 |
| `app/routes.py` | Trả `parse_tree` qua API CYK |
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

### Pseudocode dựng cây theo đoạn [i, j]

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
- Luật terminal phải ứng với đoạn dài 1; `rule_rhs` và `entry.token`
  phải khớp token đầu vào. Trace terminal có `token=None` bị từ chối.
- Luật nhị phân phải có hai biến con khớp vế phải.
- `split` phải là số nguyên, không phải boolean,
  và thỏa `1 <= split < length`.
- Chuỗi lá cuối cùng phải khớp token đầu vào.

## 9. Kiểm thử

Hai file kiểm thử:

| File | Số ca đạt | Phạm vi |
| --- | ---: | --- |
| `tests/test_parse_tree.py` | 24 | Cấu trúc cây, dữ liệu lỗi và nhánh bảo vệ cuối |
| `tests/test_parse_tree_t19.py` | 22 | Metadata, pipeline và API phục vụ T19 |
| Tổng T18 và dữ liệu bàn giao T19 | 46 | Tất cả các ca trên |

Các nhóm trường hợp đã kiểm thử:

| Nhóm | Nội dung |
| --- | --- |
| Cây nhỏ nhất cho chuỗi không rỗng | Grammar `S → a` |
| Thứ tự con | Giữ đúng thứ tự trái sang phải |
| Epsilon | Gốc có một lá `ε`, chuỗi lá trả về rỗng |
| Rejected | Không tạo cây |
| Cây sâu | Cây ban đầu và cây lệch với chuỗi dài 15, 20 token |
| Chỉ số đoạn con | Truy vết đoạn có vị trí bắt đầu khác 0 |
| Grammar mơ hồ | Nhiều điểm chia và nhiều production tại cùng một điểm chia |
| Tính nhất quán | Đảo thứ tự lưu trace vẫn chọn cùng một cây |
| Không thay đổi đầu vào | Dựng và sửa cây không làm thay đổi CYKResult |
| Ký hiệu bắt đầu | Hỗ trợ ký hiệu bắt đầu khác `S` |
| Dữ liệu lỗi | Sai kiểu, thiếu trace, split sai, token sai hoặc `None`, sai biến/tọa độ, source không hỗ trợ |
| Terminal nhiều ký tự và toán tử | `id`, `num`, `+`, `*`, `(`, `)` |
| Metadata | Tọa độ, luật được chọn, split, ô con, lá, epsilon và số lựa chọn |
| Tích hợp pipeline | CFG → CNF → CYK → cây cho chuỗi `abc`, `aabc` |
| API | Accepted, Rejected, epsilon và CFG chưa ở CNF qua `POST /api/cyk` |
| Nhánh bảo vệ cuối | Giả lập lỗi thu thập lá bằng `monkeypatch`, kiểm tra phát sinh `ValueError` |
| Đầu ra | Alias, xuất qua package và dữ liệu JSON |

Kiểm tra cấu trúc cây bao gồm đối chiếu luật sinh
và chuỗi lá, không chỉ kiểm tra trạng thái Accepted.

Các lệnh dưới đây chạy tại thư mục gốc repository, dùng trực tiếp Python
trong `.venv`, không cần kích hoạt môi trường.

Test thuật toán và cấu trúc cây:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_parse_tree.py -v
```

Kết quả: **24 passed**.

Test metadata, tích hợp và API:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_parse_tree_t19.py -v
```

Kết quả: **22 passed**.

Tổng hợp hai file:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_parse_tree.py tests/test_parse_tree_t19.py -q
```

Kết quả: **46 passed**. Có thể đổi `-q` thành `-v` để xem từng ca test.

Kiểm tra import qua package:

```powershell
.\.venv\Scripts\python.exe -c "from app.algorithms.cyk import ParseTreeNode, build_parse_tree, buildParseTree; assert buildParseTree is build_parse_tree; print('Import T18 OK')"
```

Kết quả: **Import T18 OK**.

Kiểm thử toàn bộ dự án:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Kết quả: **737 passed**. Thời gian chạy có thể khác nhau giữa các lần;
số ca và trạng thái đạt được dùng để đối chiếu kết quả.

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

`terminal_yield()` dùng một danh sách tích lũy chung, duyệt mỗi nút
một lần, nên có thời gian `O(n)`. Chi phí chọn backpointer vẫn phụ thuộc
số lựa chọn và thao tác sắp xếp trong `traces_for()`.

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
- Cây JSON có metadata truy vết cho T19.
- Trường `parse_tree` trong phản hồi API CYK.
- Bộ kiểm thử cấu trúc cây, metadata, pipeline và API.
- Phân tích bộ nhớ, pseudocode, báo cáo coverage và ảnh minh chứng.

## 12. Hình ảnh minh chứng

### Thuật toán và cấu trúc cây — 24 ca đạt

![Kiểm thử thuật toán T18: 24 passed](evidence/T18/01-t18-core-tests-24-passed.png)

### Metadata, tích hợp và API — 22 ca đạt

![Kiểm thử metadata và API: 22 passed](evidence/T18/02-t18-metadata-api-tests-22-passed.png)

### Tổng hợp hai file — 46 ca đạt

![Tổng hợp kiểm thử T18: 46 passed](evidence/T18/03-t18-tests-46-passed.png)

### Toàn bộ dự án — 737 ca đạt

![Kiểm thử toàn bộ dự án: 737 passed](evidence/T18/04-all-tests.png)

### Coverage module dựng cây — 100%

![Coverage module dựng cây: 100%](evidence/T18/05-t18-coverage.png)

Các ảnh thể hiện kết quả chạy bằng Python trong `.venv`.
Kiểm tra import package được ghi riêng tại mục 9.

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
- terminal_yield() duyệt cây vào một danh sách tích lũy, tốn O(n) thời gian.

Bảng CYK và backpointer là dữ liệu đã có trước khi dựng cây.
Bảng biến dùng tối đa O(n² × |V|) bộ nhớ;
lưu nhiều backpointer có thể cần O(n³ × |P2|),
với P2 là tập luật nhị phân.


## 14. Dữ liệu bàn giao cho T19

API `POST /api/cyk` trả thêm trường `parse_tree` trong phản hồi thành công.
Accepted trả cây JSON; Rejected trả `null`.

| Trường trên mỗi nút | Ý nghĩa |
| --- | --- |
| `symbol`, `children` | Nhãn và các con theo thứ tự trái sang phải |
| `start`, `length` | Tọa độ ô CYK: vị trí bắt đầu từ 0, độ dài đoạn |
| `split` | Độ dài đoạn trái của luật nhị phân; không phải vị trí cắt tuyệt đối |
| `rule_lhs`, `rule_rhs` | Luật được chọn; RHS là mảng, epsilon là mảng rỗng |
| `source` | `binary`, `terminal`, `epsilon` hoặc `token` |
| `left_cell`, `right_cell` | Ô con dạng `{start, length, variable}` hoặc `null` |
| `is_leaf` | Nút không có con |
| `alternatives_count` | Số backpointer trực tiếp tại nút biến, không phải tổng số cây |

Lá terminal dùng `source=token`, không có production và có
`alternatives_count=0`. Cây epsilon không có ô DP nên `start=null`,
`length=0`; gốc có một lựa chọn epsilon, hai ô con đều là `null`.

## 15. Kiểm tra coverage

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_parse_tree.py tests/test_parse_tree_t19.py --cov=app.algorithms.cyk.parse_tree --cov-branch --cov-report=term-missing
```

Kết quả: **46 passed**, coverage module
`app.algorithms.cyk.parse_tree` đạt **100% khi đo cả dòng và nhánh**.

| Stmts | Miss | Branch | BrPart | Cover | Missing |
| ---: | ---: | ---: | ---: | ---: | --- |
| 73 | 0 | 28 | 0 | 100% | Không có |

Ca `test_leaf_yield_mismatch_raises_error` dùng `monkeypatch` để giả lập
`terminal_yield()` trả về `["b"]` trong khi đầu vào là `["a"]`.
Ca này xác minh nhánh bảo vệ cuối phát sinh `ValueError` khi chuỗi lá sai;
đây là kiểm thử giả lập lỗi hàm phụ, không phải một grammar hợp lệ sinh cây sai.
Pytest tự khôi phục hàm sau test. Các test grammar vẫn đối chiếu luật sinh
và chuỗi lá độc lập với ca giả lập này.

Coverage 100% chỉ áp dụng cho module dựng cây với hai file test nêu trên,
không phải coverage toàn bộ dự án và không bảo đảm đã kiểm tra mọi đầu vào.
Mốc `[52%]` sau file test đầu là tiến trình 24/46 test, không phải coverage.

## 16. Tài liệu tham khảo và sử dụng AI

- Bài giảng `Chuong4_FCG(1).pdf`: cây dẫn xuất (trang 7), CNF
  (trang 20–21), CYK (trang 28–31).
- Đặc tả T18 trong bảng phân công của nhóm.
- ChatGPT hỗ trợ rà soát, đề xuất metadata cho T19, tối ưu thu thập lá,
  bổ sung kiểm thử (gồm ca giả lập lỗi bằng `monkeypatch`), hướng dẫn chạy
  trong `.venv`, đo coverage và cách trình bày tài liệu.
  TV4 chịu trách nhiệm kiểm tra và giải thích nội dung bàn giao.

## 17. PR và CI

- PR ban đầu: [#34](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/34),
  đã merge vào `develop`.
- CI của commit ban đầu `6681f09e6036b1835b9d969bd476ff1945e0893b`:
  [run 48734162077](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/actions/runs/48734162077),
  trạng thái `success` tại thời điểm kiểm tra.
- Bản bổ sung nằm trên nhánh `fix/T18-parse-tree-metadata-tests`:
  đã kiểm tra tại máy với **46 test T18/API đạt, 737 test toàn dự án đạt,
  coverage module dựng cây 100%**.
- Cập nhật liên kết PR của nhánh sửa và kết quả CI sau khi push.
  Kết quả CI ban đầu không thay thế CI bản bổ sung.
