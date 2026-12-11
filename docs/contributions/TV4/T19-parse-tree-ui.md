# T19 — Render parse tree và giải thích Accepted/Rejected

## 1. Thông tin nhiệm vụ

| Nội dung | Thông tin |
| --- | --- |
| Thành viên | TV4 — Vân |
| Nhánh | `feature/T19-parse-tree-ui` |
| Đầu ra | Parse tree UI + explanation view |
| Ngày cập nhật | 11/12/2026 |
| Dữ liệu đầu vào | Parse tree T18, trace CYK và explanation/complexity T17 |
| API tích hợp | `POST /api/cyk` |
| Kiểm thử tại máy | 20 test pytest T19 đạt, 6 test Node.js đạt, 757 test pytest toàn dự án đạt |
| Trạng thái | Đã triển khai chức năng, có kiểm thử tự động và ảnh demo; Các thao tác tại mục 9.3 đã được kiểm tra trực tiếp trên Chrome và đạt trong các trường hợp đã thử.|

T19 hiển thị cây đã được T18 dựng và nội dung giải thích do T17 cung cấp.

JavaScript chỉ chuyển dữ liệu thành node/edge, bố trí cây và định dạng nội dung. Không chạy lại CYK, tính lại membership, đếm cây hoặc dựng explanation backend.

## 2. Đối chiếu yêu cầu nhiệm vụ

| Yêu cầu | Cách thực hiện | Bằng chứng hiện có |
| --- | --- | --- |
| Nhận parse tree T18 và explanation T17 | Đọc `parse_tree`, `cyk.trace`, `explanation`, `complexity` từ API | Kiểm thử API cho Accepted, Rejected, epsilon, mơ hồ và lỗi |
| Render cây dễ đọc, liên kết production/backpointer | SVG giữ thứ tự trái/phải; chọn node mở inspector | Test layout/trace; ảnh cây và node sâu |
| Hiển thị Accepted/Rejected từ dữ liệu backend | Dùng `membership`, `accepted`, `summary`, `rejection_reasons` | Test contract và ảnh kết luận/lý do |
| Xử lý cây sâu/rộng, mơ hồ, reset và đổi input | Duyệt lặp, cuộn, zoom, cảnh báo; reset và loại phản hồi cũ | Test cây 200 token; ảnh cây 20 token và grammar mơ hồ; các thao tác đã được test ở mục 9 |
| Bàn giao UI, ảnh demo, kiểm thử và Markdown | Các file ở mục 3, ảnh ở mục 10 | Có mã nguồn, test, tài liệu và ảnh thực tế |

Bảng CYK tam giác và điều khiển Next/Previous/Reset chạy từng bước thuộc T20.

Reset của T19 là dọn cây và kết quả khi người dùng thay đổi dữ liệu hoặc chọn **Xóa dữ liệu**.

## 3. Các file bàn giao

Các đường dẫn sau tính từ thư mục gốc repository.

| File | Vai trò |
| --- | --- |
| `app/static/js/parse-tree.js` | Chuyển cây thành scene, layout SVG, explanation, inspector, zoom và reset |
| `app/templates/index.html` | Vùng explanation, cây, toolbar và inspector |
| `app/static/css/style.css` | Màu trạng thái, node/cạnh, khung cuộn và responsive |
| `app/static/js/app.js` | Tích hợp view với luồng CYK, dọn kết quả và loại phản hồi lỗi thời |
| `app/routes.py` | Bổ sung cây null trong phản hồi lỗi CYK và thống nhất schema lỗi nội bộ |
| `tests/test_parse_tree_ui.py` | Kiểm thử template, tài nguyên, contract API và gọi bộ test Node.js |
| `tests/test_parse_tree_view.cjs` | Kiểm thử metadata, trace và layout bằng JavaScript |
| `docs/contributions/TV4/T19-parse-tree-ui.md` | Báo cáo và hướng dẫn kiểm chứng |
| `docs/contributions/TV4/evidence/T19/` | Ảnh giao diện và kết quả kiểm thử |

Trong HTML, `parse-tree.js` được nạp trước `app.js`, cả hai sử dụng `defer`.

Phần hiển thị văn phạm, chuỗi và các bước chuyển CNF sẵn có được giữ trong `showSuccessResult()`.

T19 thay thông báo CYK tạm bằng:

```javascript
if (mode === "cyk") {
    window.ParseTreeView.render(data);
} else {
    window.ParseTreeView.reset();
}
```

Các chức năng CFG/CNF của những thành viên khác tiếp tục sử dụng luồng xử lý hiện có.

## 4. Contract dữ liệu và quy đổi chỉ số

### 4.1. Dữ liệu từ API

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

### 4.2. Metadata trên node T18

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

### 4.3. Quy đổi theo slide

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

## 5. Layout và tương tác

### 5.1. Chuyển dữ liệu thành scene

`annotateTreeWithTraces()`:

1. Duyệt cấu trúc T18 bằng stack.
2. Tạo ID, parent, depth và danh sách con.
3. Giữ nguyên thứ tự con nhận từ API.
4. Lập Map trace theo `(start, length, symbol)`.
5. Đối chiếu `source`, `split`, `rule_rhs` để xác định backpointer đang dùng.

Việc đảo thứ tự các entry trong trace không làm UI chọn nhầm backpointer của cây T18.

### 5.2. Bố trí cây

`layoutTree()`:

1. Đặt các lá từ trái sang phải.
2. Chọn chiều rộng node dựa trên độ dài nhãn.
3. Giữ khoảng cách ngang giữa các lá.
4. Đặt các tầng cách nhau 88px.
5. Duyệt ngược danh sách node để đặt cha giữa các con.
6. Tạo danh sách cạnh nối cha với con.

Cách duyệt lặp tránh sử dụng đệ quy trong phần layout JavaScript.

### 5.3. Chọn node và inspector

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

### 5.4. Cây sâu/rộng và khả năng đọc

- Khung cây có thanh cuộn ngang và dọc.
- Zoom giới hạn từ 25% đến 180%.
- **Vừa khung** điều chỉnh theo chiều rộng viewport.
- Mức zoom tối thiểu là 25%, nên cây rất lớn vẫn cần cuộn.
- Màu phân biệt biến, terminal/epsilon và node nhiều backpointer.
- Nhãn dài được rút gọn trên hình; tên đầy đủ có trong tooltip và inspector.
- CSS chuyển inspector xuống dưới cây khi màn hình hẹp.
- Dữ liệu API được đưa vào `textContent` và phần tử DOM/SVG.

### 5.5. Chi phí xử lý giao diện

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

## 6. Trạng thái và quản lý request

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

## 7. Pseudocode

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

## 8. Kiểm thử tự động

Các lệnh chạy tại thư mục gốc repository, sử dụng Python trong `.venv`.

Kết quả đã chạy trên code nhánh T19 tại máy ngày 11/12/2026.

### 8.1. Lệnh kiểm tra

```powershell
node --check app/static/js/parse-tree.js
node --check app/static/js/app.js

.\.venv\Scripts\python.exe -m pytest tests/test_parse_tree_ui.py -v

node --test tests/test_parse_tree_view.cjs

.\.venv\Scripts\python.exe -m pytest -q
```

### 8.2. Kết quả thực tế

| Kiểm tra | Kết quả |
| --- | --- |
| Cú pháp `parse-tree.js` | Đạt, không báo lỗi |
| Cú pháp `app.js` | Đạt, không báo lỗi |
| `tests/test_parse_tree_ui.py` | **20 passed**, không skip |
| `tests/test_parse_tree_view.cjs` | **6 pass, 0 fail, 0 skipped** |
| Toàn bộ pytest | **757 passed**, không skip |

Một test pytest gọi bộ 6 test Node.js. Không cộng thành 26 test pytest riêng của T19.

Hai lệnh `node --check` chỉ kiểm tra cú pháp. Không in lỗi và trả về dấu nhắc PowerShell là hoàn thành kiểm tra cú pháp thành công.

Thời gian chạy có thể khác nhau giữa các lần đo.

### 8.3. Phạm vi 20 ca pytest

| Nhóm | Số ca | Nội dung |
| --- | ---: | --- |
| Template | 1 | ID không trùng, đủ vùng UI và đúng thứ tự script |
| Static assets | 3 | JS/CSS được phục vụ thành công |
| Accepted | 6 | Kinh điển, biểu thức, epsilon, mơ hồ, start S0 và cây sâu |
| Rejected | 3 | `aa`, `ba`, `ax` với grammar chỉ sinh `ab`; có lý do và cây null |
| Mơ hồ | 1 | Phân biệt 3 lựa chọn gốc với tổng 5 cây |
| Input không hợp lệ | 3 | Sai grammar, thiếu chuỗi và start không hợp lệ |
| Request không phải JSON | 1 | Schema lỗi có cây null |
| Lỗi nội bộ giả lập | 1 | HTTP 500 có cây null và explanation lỗi |
| Chạy test JavaScript | 1 | Gọi 6 test Node.js và kiểm tra mã thoát |
| Tổng | **20** | Tất cả đạt |

### 8.4. Phạm vi 6 ca Node.js

1. Đọc metadata/trace trực tiếp và không thay đổi input.
2. Giữ thứ tự trái/phải, cha nằm giữa và cạnh nối đúng tầng.
3. Epsilon không có ô DP giả.
4. Đảo trace vẫn xác định đúng backpointer T18 đã chọn.
5. Layout cây lệch 200 token bằng duyệt lặp, tọa độ hữu hạn.
6. Nhãn dài có khoảng cách phù hợp; cây null được xử lý an toàn.

### 8.5. Giới hạn của kết quả kiểm thử

Test Python kiểm tra template/API. Test Node kiểm tra metadata/layout.

Các test này không thực thi click, bàn phím, CSS responsive hoặc luồng request/reset trong trình duyệt.

Các lệnh trên không đo coverage JavaScript.

757 test pytest đạt cho thấy bộ kiểm thử hiện có không phát hiện hồi quy; không đồng nghĩa mọi thao tác giao diện đã được kiểm tra tự động.

## 9. Demo và kiểm thử trực tiếp trên trình duyệt

### 9.1. Chạy ứng dụng

```powershell
.\.venv\Scripts\python.exe run.py
```

Mở:

```text
http://127.0.0.1:5000
```

Nhập grammar, ký hiệu bắt đầu và chuỗi, sau đó chọn **Chạy CYK**.

Để kiểm tra chuỗi rỗng, nhập `ε` vào ô chuỗi.

### 9.2. Các trường hợp đã có ảnh thực tế

| Ca demo | Đầu vào | Kết quả quan sát |
| --- | --- | --- |
| Accepted và mơ hồ | `S -> SS \| a`, start `S`, chuỗi `aaaa` | Accepted, Mơ hồ, 3 lựa chọn gốc, tổng 5 cây; có cây và inspector |
| Epsilon | `S -> a S b \| ε`, start `S`, chuỗi `ε` | Accepted, cây `S0 -> ε`, source epsilon, không có ô DP giả |
| Rejected | Cùng grammar epsilon, chuỗi `aab` | Rejected, `NO_VALID_COMBINATION`, không có cây và toolbar bị vô hiệu |
| Cây sâu | `S -> AB`, `A -> a`, `B -> AB \| b`, start `S`, chuỗi 19 ký tự `a` rồi `b` | Accepted, n = 20, zoom 95%, có thanh cuộn ngang/dọc |
| Chọn node sâu | Chọn `B` sinh `ab` trong cây trên | Inspector đổi sang `T[18, 2]`, đoạn `[19, 20]`, luật `B -> A B`, split = 1 và hai ô con đúng |

Ảnh chứng minh trạng thái đang hiển thị. Riêng ảnh zoom 95% không chứng minh đã thử đủ cả ba nút giảm/tăng/Vừa khung.

### 9.3.  Kết quả kiểm thử trực tiếp trên trình duyệt

| Thao tác | Kết quả thực tế | Trạng thái |
| --- | --- | --- |
| Giảm/tăng zoom và Vừa khung | Phần trăm và kích thước cây cập nhật; thử 100% → 110% → 90% → Vừa khung. Sau đó vẫn chọn được node và cập nhật inspector | Đạt |
| Sửa input | Lần lượt sửa grammar, ký hiệu bắt đầu và chuỗi sau khi có kết quả; cây, inspector và explanation cũ được dọn, trở về trạng thái chờ | Đạt |
| Xóa dữ liệu và nạp ví dụ | Thử từng thao tác sau kết quả Accepted; không giữ cây/selection/explanation cũ, zoom trở về 100% | Đạt |
| Request đến muộn | Dùng phiên chạy thử trì hoãn phản hồi API 4 giây; đổi input hoặc reset khi request đang chờ. Sau khi phản hồi cũ được giải phóng, kết quả cũ không xuất hiện lại. Chạy request mới sau reset vẫn thành công | Đạt |
| Bàn phím | Tab chuyển focus tới node; Enter chọn biến B, Space chọn lá b; inspector cập nhật đúng, focus hiển thị rõ | Đạt |
| Màn hình 390px | Kiểm tra tại viewport 390 × 844; không tràn ngang toàn trang, inspector nằm dưới cây. Vừa khung về 34%, vẫn chọn node và cuộn đọc nội dung được | Đạt |
| Demo kinh điển và biểu thức | Ví dụ baaba và id + id * id đều Accepted; có cây CNF, production, tọa độ và thông tin truy vết trong inspector | Đạt |

## 10. Ảnh minh chứng

Giữ nguyên tên và thư mục ảnh thực tế đang có trong repository.

Các ảnh bổ sung về input, thống kê và chuyển CNF được lưu cùng từng bộ demo.

### 10.1. Accepted và grammar mơ hồ

![Accepted, 3 lựa chọn gốc và tổng 5 cây](<evidence/T19/Grammar mơ hồ/ảnh 2.png>)

![Cây T18 chọn cho chuỗi aaaa](<evidence/T19/Grammar mơ hồ/ảnh 4.png>)

![Inspector và các backpointer tại gốc](<evidence/T19/Grammar mơ hồ/ảnh 5.png>)

### 10.2. Epsilon

![Cây S0 sinh epsilon và inspector không có ô DP giả](<evidence/T19/Grammar epsilon (accepted)/ảnh 3.png>)

### 10.3. Rejected

![Rejected và nguyên nhân từ backend](<evidence/T19/Grammar epsilon (rejected)/ảnh 2.png>)

![Rejected không có cây và vô hiệu toolbar](<evidence/T19/Grammar epsilon (rejected)/ảnh 3.png>)

### 10.4. Cây sâu và chọn node

![Cây 20 token với zoom và khung cuộn](<evidence/T19/Grammar dạng cây sâu/ảnh 3.png>)

![Chọn node B tại ô start 18 length 2 và đối chiếu production cùng hai ô con](<evidence/T19/Grammar dạng cây sâu/deep-node-inspector.png>)

### 10.5. Kiểm thử tự động

![Kiểm thử T19: 20 passed](evidence/T19/01-t19-tests-20-passed.png)

![JavaScript: 6 pass, 0 fail, 0 skipped](evidence/T19/02-t19-javascript-tests-6-passed.png)

![Toàn dự án: 757 passed](evidence/T19/03-all-tests-757-passed.png)

## 11. Nội dung chuẩn bị bảo vệ

### T19 lấy kết luận ở đâu?

Từ `explanation` của T17 qua API.

Không suy ra Accepted/Rejected từ việc có cây hay không và không kiểm tra lại membership trong JavaScript.

### Vì sao cây có S0 hoặc biến trung gian?

Đây là cây của văn phạm CNF mà CYK sử dụng.

Chuyển CNF có thể tạo ký hiệu bắt đầu mới hoặc biến trung gian. T19 hiển thị cây T18 cung cấp, không khôi phục thành cây của grammar gốc.

### Node liên kết backpointer như thế nào?

Dùng `(start, length, symbol)` để tìm nhóm trace.

Sau đó so khớp `source`, `split`, `rule_rhs` để nhận ra luật đang dùng. Inspector đọc metadata và hiển thị các lựa chọn còn lại của nhóm đó.

### Vì sao aaaa có cả số 3 và số 5?

Grammar `S -> SS | a` có 3 lựa chọn trực tiếp tại gốc cho `aaaa`, ứng với split 1, 2, 3.

Tổng số cây đầy đủ là 5 vì cây con cũng có thể có nhiều cách dẫn xuất.

Hai số do backend cung cấp; UI không đếm lại.

### Vì sao cần AbortController và requestVersion?

AbortController hủy việc chờ request cũ.

requestVersion kiểm tra phản hồi sau các bước bất đồng bộ, tránh kết quả cũ xuất hiện khi input đã đổi hoặc reset.

### Bộ test chứng minh những gì?

20 ca pytest kiểm tra vùng UI, tài nguyên và contract API. Trong đó một ca gọi 6 test Node.js về trace/layout.

757 test pytest đạt cho thấy bộ kiểm thử hiện có không phát hiện hồi quy.

Các thao tác tại mục 9.3 đã được kiểm tra trực tiếp trên Chrome và đạt trong các trường hợp đã thử.

## 12. Tài liệu tham khảo 

- Đặc tả T19 trong bảng phân công của nhóm.
- [T18 — Backpointer và parse tree](T18-backpointer.md): cấu trúc cây, metadata truy vết và quy đổi chỉ số theo slide.
- Mã nguồn T17 trong repository: explanation model/API và complexity được cung cấp qua `POST /api/cyk`.
- Bài giảng `Chuong4_FCG.pdf`: cơ sở cây dẫn xuất, CNF và CYK.
