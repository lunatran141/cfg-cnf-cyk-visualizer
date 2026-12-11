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

## 10. Ảnh minh chứng và mục đích sử dụng

Thư mục `docs/contributions/TV4/evidence/T19/` lưu 28 ảnh:
3 ảnh kiểm thử tự động và 25 ảnh chụp giao diện.

Các ảnh được sử dụng để:

- Đối chiếu dữ liệu nhập với kết quả hiển thị.
- Minh chứng giao diện cây, explanation và inspector của T19.
- Ghi nhận việc tích hợp với các chức năng CFG/CNF có sẵn.
- Cung cấp tư liệu cho báo cáo tổng hợp và slide bảo vệ.

Ảnh CFG/CNF là minh chứng bổ sung cho luồng tích hợp, không được tính là
chức năng chuyển đổi CNF do T19 triển khai.

Các ảnh dưới đây ghi nhận phiên bản T19 ban đầu. Nếu giao diện đã đổi
nhãn hoặc bổ sung xử lý phòng thủ, các ảnh này vẫn được giữ để đối chiếu;
cần ảnh hoặc kết quả kiểm tra mới để minh chứng riêng cho bản sửa đó.

### 10.1. Tổng hợp các bộ ảnh

| Bộ ảnh | Số ảnh | Mục đích chính |
| --- | ---: | --- |
| Kiểm thử tự động | 3 | Ghi nhận kết quả pytest T19, test JavaScript và kiểm thử toàn dự án |
| Grammar mơ hồ | 7 | Minh chứng Accepted, cảnh báo mơ hồ, cây được chọn và backpointer |
| Grammar epsilon — Accepted | 6 | Minh chứng chuỗi rỗng được chấp nhận và cây epsilon không có ô DP giả |
| Grammar epsilon — Rejected | 5 | Minh chứng chuỗi aab bị từ chối và giao diện không hiển thị cây |
| Grammar dạng cây sâu | 7 | Minh chứng cây 20 token, khung cuộn và inspector của node sâu |
| Tổng | **28** | Giữ đầy đủ ảnh để đối chiếu và sử dụng trong báo cáo/slide |

Tên thư mục `Grammar epsilon (rejected)` chỉ bộ ảnh dùng grammar có luật
epsilon. Chuỗi bị từ chối trong bộ ảnh này là `aab`, không phải chuỗi rỗng.

### 10.2. Minh chứng kiểm thử tự động

| Ảnh | Nội dung quan sát | Dùng để minh chứng |
| --- | --- | --- |
| [01-t19-tests-20-passed.png](evidence/T19/01-t19-tests-20-passed.png) | Hai lệnh kiểm tra cú pháp JavaScript và 20 ca pytest T19 đạt | Template, tài nguyên và contract API phục vụ UI T19; có ca gọi bộ test Node.js |
| [02-t19-javascript-tests-6-passed.png](evidence/T19/02-t19-javascript-tests-6-passed.png) | 6 test JavaScript đạt, không fail và không skip | Metadata, liên kết trace, hình học layout, epsilon, cây lệch 200 token và nhãn dài |
| [03-all-tests-757-passed.png](evidence/T19/03-all-tests-757-passed.png) | Toàn bộ pytest đạt 757 ca | Bộ kiểm thử hiện có của dự án không phát hiện hồi quy tại lần chạy được chụp |

Một ca trong 20 test pytest gọi bộ 6 test Node.js. Không cộng thành
26 test pytest riêng của T19.

Các ảnh terminal không thay thế kiểm tra tương tác trực tiếp trong
trình duyệt và không phải báo cáo coverage JavaScript.

![Kiểm tra cú pháp JavaScript và 20 ca pytest T19 đạt](evidence/T19/01-t19-tests-20-passed.png)

![Sáu test JavaScript đạt, không fail và không skip](evidence/T19/02-t19-javascript-tests-6-passed.png)

![Toàn bộ dự án đạt 757 test pytest](evidence/T19/03-all-tests-757-passed.png)

### 10.3. Grammar mơ hồ — Accepted, cây và backpointer

Đầu vào:

```text
S -> SS | a
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `aaaa`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](<evidence/T19/Grammar mơ hồ/ảnh 1.png>) | Grammar, ký hiệu bắt đầu và chuỗi aaaa | Ghi nhận đầu vào để tái hiện ca kiểm tra |
| [ảnh 2.png](<evidence/T19/Grammar mơ hồ/ảnh 2.png>) | Accepted, badge Mơ hồ, 3 lựa chọn tại gốc và tổng 5 cây | Minh chứng UI hiển thị kết luận và thông tin mơ hồ từ T17 |
| [ảnh 3.png](<evidence/T19/Grammar mơ hồ/ảnh 3.png>) | Các split 1, 2, 3; hai đoạn nguồn và bảng thống kê | Minh chứng phần luật/điểm chia và complexity được trình bày trên giao diện |
| [ảnh 4.png](<evidence/T19/Grammar mơ hồ/ảnh 4.png>) | Một cây có bốn lá a; các node nhiều backpointer được phân biệt màu | Minh chứng render một cây do T18 chọn và chú giải trạng thái node |
| [ảnh 5.png](<evidence/T19/Grammar mơ hồ/ảnh 5.png>) | Inspector gốc S tại T[0, 4], production S → S S, split 1 và danh sách backpointer | Minh chứng liên kết node với production, tọa độ và các lựa chọn truy vết |
| [ảnh 6.png](<evidence/T19/Grammar mơ hồ/ảnh 6.png>) | Văn phạm đã phân tích và bốn token a | Đối chiếu dữ liệu đầu vào đã được parser xử lý với dữ liệu hiển thị |
| [ảnh 7.png](<evidence/T19/Grammar mơ hồ/ảnh 7.png>) | Các bước CNF giữ nguyên grammar S → S S hoặc a | Minh chứng bổ sung rằng phần hiển thị CFG/CNF có sẵn vẫn được giữ trong luồng tích hợp |

Số 3 là số lựa chọn trực tiếp tại gốc. Số 5 là tổng số cây đầy đủ do
backend cung cấp. UI không tự đếm lại hai giá trị này.

Ảnh inspector có tiêu đề danh sách gồm 3 backpointer; ảnh luật/điểm chia
thể hiện riêng cả ba split.

![Accepted và cảnh báo mơ hồ với 3 lựa chọn gốc, tổng 5 cây](<evidence/T19/Grammar mơ hồ/ảnh 2.png>)

![Một cây được T18 chọn cho chuỗi aaaa](<evidence/T19/Grammar mơ hồ/ảnh 4.png>)

![Inspector gốc S và thông tin backpointer](<evidence/T19/Grammar mơ hồ/ảnh 5.png>)

### 10.4. Grammar có epsilon — Chuỗi rỗng được chấp nhận

Đầu vào:

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `ε`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 1.png>) | Grammar có luật epsilon và ô chuỗi nhập ε | Ghi nhận đầu vào của ca chuỗi rỗng |
| [ảnh 2.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 2.png>) | Accepted, ký hiệu bắt đầu CNF S0, một cây và thống kê n = 0 | Minh chứng explanation và complexity cho trường hợp chuỗi rỗng |
| [ảnh 3.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 3.png>) | Cây S0 → ε; inspector source epsilon, không có ô DP, split và ô con để trống | Minh chứng trực tiếp cách T19 render cây epsilon và xử lý tọa độ đặc biệt |
| [ảnh 4.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 4.png>) | Chuỗi được nhận diện có độ dài 0; phần loại epsilon và luật đơn vị | Đối chiếu đầu vào rỗng với quá trình tạo ký hiệu bắt đầu CNF mới |
| [ảnh 5.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 5.png>) | Các bước loại ký hiệu vô ích và thay terminal trong luật dài | Minh chứng bổ sung cho việc giữ phần hiển thị chuyển CNF có sẵn |
| [ảnh 6.png](<evidence/T19/Grammar epsilon (accepted)/ảnh 6.png>) | Nhị phân hóa và grammar CNF cuối cùng có S0 → ε | Đối chiếu nguồn production của cây epsilon với grammar CNF dùng cho CYK |

Ký hiệu bắt đầu của grammar gốc là S; sau chuyển CNF, backend sử dụng
S0 trong ca này. T19 hiển thị cây và ký hiệu do backend cung cấp.

![Cây epsilon và inspector không gán ô DP giả](<evidence/T19/Grammar epsilon (accepted)/ảnh 3.png>)

### 10.5. Grammar có epsilon — Chuỗi aab bị từ chối

Đầu vào:

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `aab`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](<evidence/T19/Grammar epsilon (rejected)/ảnh 1.png>) | Grammar và chuỗi aab | Ghi nhận đầu vào để tái hiện ca Rejected |
| [ảnh 2.png](<evidence/T19/Grammar epsilon (rejected)/ảnh 2.png>) | Rejected, nguyên nhân NO_VALID_COMBINATION, ô đích rỗng và tổng số cây bằng 0 | Minh chứng UI hiển thị kết luận, nguyên nhân và thống kê từ T17 |
| [ảnh 3.png](<evidence/T19/Grammar epsilon (rejected)/ảnh 3.png>) | Thông báo không có cây, toolbar zoom bị vô hiệu; bên dưới vẫn có thông tin grammar/chuỗi | Minh chứng trạng thái cây khi Rejected và luồng hiển thị dữ liệu đầu vào |
| [ảnh 4.png](<evidence/T19/Grammar epsilon (rejected)/ảnh 4.png>) | Các bước chuyển CNF từ grammar ban đầu | Minh chứng bổ sung rằng chuỗi được xét trong luồng CFG → CNF → CYK |
| [ảnh 5.png](<evidence/T19/Grammar epsilon (rejected)/ảnh 5.png>) | Bước nhị phân hóa và grammar CNF cuối cùng | Đối chiếu grammar CNF dùng trong lần chạy Rejected |

Ở phiên bản được chụp, mã nguyên nhân được hiển thị trực tiếp.
Nếu đã bổ sung nhãn tiếng Việt, mã gốc có thể được giữ trong tooltip.

Ảnh không có cây chứng minh trạng thái Rejected đang hiển thị; riêng ảnh
này không chứng minh đầy đủ thao tác reset hoặc ngăn phản hồi đến muộn.
Các thao tác đó được ghi nhận riêng tại mục 9.3.

![Kết luận Rejected và nguyên nhân do T17 cung cấp](<evidence/T19/Grammar epsilon (rejected)/ảnh 2.png>)

![Rejected không có cây và toolbar zoom bị vô hiệu](<evidence/T19/Grammar epsilon (rejected)/ảnh 3.png>)

### 10.6. Cây sâu — Chuỗi 20 token và chọn node bên trong

Đầu vào:

```text
S -> AB
A -> a
B -> AB | b
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra gồm 19 ký tự `a`, sau đó là `b`, tổng cộng 20 token.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](<evidence/T19/Grammar dạng cây sâu/ảnh 1.png>) | Grammar tạo cây lệch và chuỗi kiểm tra | Ghi nhận đầu vào để tái hiện ca cây sâu |
| [ảnh 2.png](<evidence/T19/Grammar dạng cây sâu/ảnh 2.png>) | Accepted, n = 20, một cây và bảng complexity | Minh chứng explanation và thống kê cho chuỗi dài hơn các ví dụ nhỏ |
| [ảnh 3.png](<evidence/T19/Grammar dạng cây sâu/ảnh 3.png>) | Cây lệch ở mức zoom 95%, có thanh cuộn ngang/dọc | Minh chứng bố trí cây sâu trong viewport có giới hạn kích thước |
| [ảnh 4.png](<evidence/T19/Grammar dạng cây sâu/ảnh 4.png>) | Inspector gốc S tại T[0, 20], đoạn [1, 20], luật S → A B và hai ô con | Minh chứng metadata của node gốc và quy đổi chỉ số theo slide |
| [ảnh 5.png](<evidence/T19/Grammar dạng cây sâu/ảnh 5.png>) | Parser nhận diện 20 token; các phần CFG/CNF tiếp tục hiển thị | Đối chiếu độ dài chuỗi và ghi nhận phần giao diện tích hợp có sẵn |
| [ảnh 6.png](<evidence/T19/Grammar dạng cây sâu/ảnh 6.png>) | Grammar CNF cuối cùng giữ nguyên các luật | Đối chiếu các production xuất hiện trên cây với grammar CNF |
| [deep-node-inspector.png](<evidence/T19/Grammar dạng cây sâu/deep-node-inspector.png>) | Node B tại T[18, 2], đoạn [19, 20], chuỗi con ab, luật B → A B và hai ô con | Minh chứng chọn node sâu và cập nhật inspector theo node được chọn |

Tại node B sinh ab:

```text
Ô CYK: T[18, 2]
Đoạn theo slide: [19, 20]
Production: B → A B
split: 1
Ô trái: T[18, 1] · A
Ô phải: T[19, 1] · B
```

Ảnh cây sâu ghi nhận trạng thái zoom và thanh cuộn. Việc thử riêng các
nút tăng, giảm và Vừa khung được ghi tại mục 9.3.

![Cây sâu với mức zoom 95% và thanh cuộn ngang/dọc](<evidence/T19/Grammar dạng cây sâu/ảnh 3.png>)

![Inspector của node B tại T18,2 sau khi chọn node sâu](<evidence/T19/Grammar dạng cây sâu/deep-node-inspector.png>)

### 10.7. Phạm vi sử dụng minh chứng

- Dùng ảnh input để trình bày điều kiện của từng ca demo.
- Dùng ảnh explanation để đối chiếu kết luận và lý do từ T17.
- Dùng ảnh cây và inspector để minh chứng phần UI của T19.
- Dùng ảnh CFG/CNF làm bối cảnh pipeline và tư liệu bổ sung khi bảo vệ.
- Dùng ba ảnh terminal để ghi nhận kết quả kiểm thử tại máy.
- Kết quả thao tác bàn phím, màn hình 390px, reset và request đến muộn
  được ghi tại mục 9.3; không suy ra các kết quả này chỉ từ ảnh cây tĩnh.
- Bộ ảnh hiện tại không chứng minh riêng hai tình huống phòng thủ:
  viewport chưa có chiều rộng hợp lệ và node bị thiếu tọa độ.
  Nếu báo cáo bản sửa bổ sung, cần ghi kết quả kiểm tra riêng cho hai ca này.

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
- Sipser, M. (2013). *Introduction to the Theory of Computation*
  (3rd ed.). Cengage Learning. ISBN 9781133187790.
  [Thông tin từ nhà xuất bản](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790).
