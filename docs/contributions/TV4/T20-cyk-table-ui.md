# T20 — Bảng CYK, chọn ô và chạy từng bước

| Thông tin | Nội dung |
| --- | --- |
| Thành viên | TV4 — Vân |
| Nhánh | `feature/T20-cyk-table-ui` |
| Ngày kiểm tra và lập minh chứng | 11/12/2026 |
| Trạng thái | Đã triển khai và kiểm tra cục bộ |
| Tài liệu | `docs/contributions/TV4/T20-cyk-table-ui.md` |
| Thư mục minh chứng | `docs/contributions/TV4/evidence/T20/` |
| Bộ ảnh hiện tại | 12 ảnh của 6 ví dụ, 2 ảnh kiểm tra Reset bước/bảng lớn và 3 ảnh kiểm thử tự động; tổng cộng 17 ảnh |

## 1. Mục tiêu và kết quả thực hiện

T20 bổ sung bảng CYK dạng tam giác từ dữ liệu thật của `/api/cyk`. Người dùng có thể chọn ô, xem luật và lý do thêm biến, tiến/lùi từng bước, đặt lại phần trình diễn hoặc xem toàn bộ bảng.

Phần kết luận phía trên là kết quả cuối của API. Bảng từng bước ban đầu ở trạng thái chưa xét; phần trình diễn không làm thay đổi kết luận chấp nhận/từ chối. Cây và inspector của T19 tiếp tục hoạt động độc lập.

| Yêu cầu | Nội dung triển khai | Căn cứ kiểm chứng |
| --- | --- | --- |
| Vẽ bảng tam giác, hiển thị tập biến từng ô | Đỉnh là đoạn dài nhất; đáy là các đoạn một token; có nhãn tọa độ, độ dài và token | Ảnh kết quả ví dụ 1, 2 và 6 |
| Next/Previous/Reset; tô ô đích và hai ô nguồn | Các nút Tiếp theo, Trước, Reset bước và Xem toàn bộ; màu đích vàng, nguồn trái xanh, nguồn phải tím | Ảnh ví dụ 1 thể hiện màu nguồn/đích; ảnh Reset bước thể hiện trạng thái 0/3; test Node kiểm tra tiến/lùi/reset |
| Chọn ô và xem start/length/split, luật, lý do thêm biến | Inspector hiển thị tọa độ, chuỗi con, tập biến, điểm chia và luật đã ghi nhận | Ảnh kết quả ví dụ 1, 3, 4 và 6 |
| Xử lý bảng lớn, ô rỗng, thao tác lặp và màn hình nhỏ | Khung cuộn, phân biệt chưa xét/rỗng, bộ đếm đóng góp khi lùi và CSS responsive | Ảnh bảng 20 token, ảnh Reset bước và ví dụ 4; test Node cho 50 token/thao tác lặp. Bố cục responsive được mô tả ở mục 5 |
| Bàn giao dữ liệu thật, ảnh, kiểm thử và Markdown | Tích hợp API hiện có, hai file test, 17 ảnh và tài liệu này | Mục 7–10 |

## 2. Các file triển khai

| File | Vai trò |
| --- | --- |
| `app/static/js/cyk-table.js` | Mô hình trình diễn, tiến/lùi/reset, bảng và inspector |
| `app/static/css/cyk-table.css` | Bố cục tam giác, màu trạng thái, focus, thanh cuộn và responsive |
| `app/templates/index.html` | Vùng bảng, các nút điều khiển, chú giải và nạp tài nguyên |
| `app/static/js/app.js` | Render dữ liệu CYK và dọn kết quả khi input/yêu cầu thay đổi |
| `tests/test_cyk_table_view.cjs` | Kiểm thử mô hình JavaScript |
| `tests/test_cyk_table_ui.py` | Template, assets, hợp đồng API và replay dữ liệu thật bằng Node |
| `docs/contributions/TV4/evidence/T20/` | Các ảnh giao diện và kết quả test |

Không thay đổi thuật toán CYK hoặc mã nguồn dựng cây T18/T19. Script T20 được nạp trước `app.js`; phiên bản cache của tài nguyên T20 và `app.js` là `20`.

## 3. Dữ liệu đầu vào và quy ước chỉ số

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

### Giới hạn của dữ liệu truy vết

Trace hiện chứa các backpointer thành công, không phải nhật ký thời gian của mọi lần thử luật. T20 trình diễn theo thứ tự `length → start → split` và chỉ thêm biến dựa trên những entry được cung cấp.

Nếu một điểm chia không có entry, giao diện ghi **“Không có phép thêm biến được ghi nhận tại bước này”**. Điều đó không đồng nghĩa toàn ô phải rỗng: ô có thể đã nhận biến ở điểm chia trước. Ví dụ 6 với chuỗi `aaab` thể hiện trường hợp này ở bước cuối.

T20 không tự chạy lại CYK hoặc tự suy ra nguyên nhân thất bại thay cho API.

## 4. Trạng thái và điều khiển từng bước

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

## 5. Bố cục, bảng lớn và vòng đời kết quả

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

## 6. Chạy giao diện

Từ thư mục gốc repository, dừng server cũ bằng Ctrl+C rồi chạy:

```powershell
.\.venv\Scripts\python.exe run.py
```

Mở `http://127.0.0.1:5000`, nhấn Ctrl+F5 để nạp tài nguyên mới. Giữ cửa sổ PowerShell mở trong lúc kiểm tra.

Với mỗi ví dụ ở mục 7: nhập grammar, ký hiệu bắt đầu và chuỗi; bấm **Chạy CYK**, sau đó dùng **Tiếp theo** hoặc **Xem toàn bộ** để đến trạng thái trong ảnh.

## 7. Các ca giao diện đã thực hiện và chụp minh chứng

### 7.1. Ví dụ 1 — Văn phạm đơn giản, chuỗi ab

```text
S -> AB
A -> a
B -> b
```

Ký hiệu bắt đầu: `S`. Chuỗi: `ab`.

Ảnh kết quả ở bước **3/3**, gồm 3 ô. Ô gốc `T[0, 2]` chứa `{ S }`; nguồn trái `T[0, 1]` chứa `{ A }`; nguồn phải `T[1, 1]` chứa `{ B }`. Inspector hiển thị `start = 0`, `length = 2`, đoạn `[1, 2]`, luật `S → A B` và `split = 1`.

Mục đích: chứng minh bảng nhỏ đúng, ba màu đích/nguồn và chi tiết lý do thêm biến.

**Dữ liệu nhập:**

![Ví dụ 1 — Văn phạm đơn giản và chuỗi ab](<evidence/T20/test UI/example 1- don gian.png>)

**Kết quả:**

![Ví dụ 1 — Bảng 3 ô, hai ô nguồn và inspector](<evidence/T20/test UI/example 1 result.png>)

### 7.2. Ví dụ 2 — CYK kinh điển, chuỗi baaba

```text
S -> AB | BC
A -> BA | a
B -> CC | b
C -> AB | a
```

Ký hiệu bắt đầu: `S`. Chuỗi: `baaba`.

Ảnh kết quả ở bước **25/25**, bảng tam giác có 15 ô. Ô gốc `T[0, 5]` chứa `{ A, C, S }`. Inspector hiển thị đoạn `[1, 5]`, chuỗi con `b a a b a` và 4 entry luật/lý do thêm biến. Ở split cuối bằng 4 không ghi nhận thêm biến; các biến trong ô được giữ từ các split trước.

Mục đích: chứng minh bảng nhiều hàng, tập nhiều biến, ô rỗng xen kẽ và inspector bên cạnh bảng.

**Dữ liệu nhập:**

![Ví dụ 2 — Văn phạm CYK kinh điển và chuỗi baaba](<evidence/T20/test UI/example 2 cyk kinh dien.png>)

**Kết quả:**

![Ví dụ 2 — Bảng tam giác 15 ô và tập biến ở ô gốc](<evidence/T20/test UI/example 2 result.png>)

### 7.3. Ví dụ 3 — Văn phạm mơ hồ, chuỗi aaaa

```text
S -> SS | a
```

Ký hiệu bắt đầu: `S`. Chuỗi: `aaaa`.

Ảnh kết quả ở bước **14/14**, bảng có 10 ô; mọi ô chứa `{ S }`. Ô gốc `T[0, 4]` đã xét 3/3 điểm chia. Inspector liệt kê 3 entry cho luật `S → S S`, tương ứng các split khác nhau.

Mục đích: chứng minh một ô có nhiều lựa chọn điểm chia và giao diện hiển thị các backpointer của văn phạm mơ hồ. Ảnh là trạng thái cuối; tính đúng của hoàn tác nhiều đóng góp được kiểm tra riêng trong test Node, không suy ra từ ảnh này.

**Dữ liệu nhập:**

![Ví dụ 3 — Văn phạm mơ hồ và chuỗi aaaa](<evidence/T20/test UI/example 3-van-pham-mo-ho.png>)

**Kết quả:**

![Ví dụ 3 — Bảng mơ hồ và nhiều lựa chọn split](<evidence/T20/test UI/example 3 result.png>)

### 7.4. Ví dụ 4 — Terminal lạ và ô rỗng, chuỗi ax

```text
S -> AB
A -> a
B -> b
```

Ký hiệu bắt đầu: `S`. Chuỗi: `ax`.

Ảnh kết quả ở bước **3/3**. Ô `T[0, 1]` có `{ A }`; ô token `x` là `T[1, 1]` chứa `∅`; ô gốc cũng chứa `∅`. Ô được chọn là `T[1, 1]`, còn ô đang xét là ô gốc: hai vai trò có dấu hiệu hiển thị riêng. Inspector ghi chuỗi con `x`, trạng thái Đã xét và không có phép thêm biến.

Mục đích: chứng minh tập rỗng được hiển thị rõ, chọn ô khác với ô đang xét và giải thích khi không có luật thêm biến. Theo văn phạm, `ax` bị từ chối; ảnh đang tập trung vào phần bảng và inspector.

**Dữ liệu nhập:**

![Ví dụ 4 — Chuỗi ax có terminal ngoài văn phạm](<evidence/T20/test UI/example 4 chuoi bi tu choi.png>)

**Kết quả:**

![Ví dụ 4 — Ô token x và ô gốc rỗng](<evidence/T20/test UI/example 4 result.png>)

### 7.5. Ví dụ 5 — Chuỗi rỗng epsilon

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`. Chuỗi: `ε`.

Ảnh kết quả hiển thị **0/0**, thông báo chuỗi có 0 token nên không tạo bảng tam giác hoặc ô DP. Các nút điều khiển bị vô hiệu hóa. Phía dưới vẫn có cây T19 `S0 → ε`, với inspector xác nhận không có ô DP cho epsilon.

Mục đích: chứng minh xử lý chuỗi rỗng đúng và T20 cùng tồn tại với cây T19.

**Dữ liệu nhập:**

![Ví dụ 5 — Văn phạm có epsilon và chuỗi rỗng](<evidence/T20/test UI/example 5 chuoi epsilon.png>)

**Kết quả:**

![Ví dụ 5 — Không tạo bảng DP giả và vẫn có cây epsilon](<evidence/T20/test UI/example 5 result.png>)

### 7.6. Ví dụ 6 — Chuỗi aaab, 4 token

```text
S -> AB
A -> a
B -> AB | b
```

Ký hiệu bắt đầu: `S`. Chuỗi: `aaab`.

Ca chụp thủ công này dùng **4 token** để dễ theo dõi từng bước. Bảng có **10 ô, 14 bước**. Ca bảng lớn 20 token được ghi riêng ở mục 7.8.

Ảnh kết quả ở bước **14/14**:

- Ba ô token `a` chứa `{ A }`; ô token `b` chứa `{ B }`.
- Ô `T[2, 2]` cho đoạn `ab` chứa `{ B, S }`.
- Ô gốc `T[0, 4]` cho đoạn `aaab` chứa `{ B, S }`.
- Inspector ô gốc hiển thị `start = 0`, `length = 4`, đoạn `[1, 4]` và 3/3 điểm chia đã xét.
- Split cuối bằng 3 không thêm biến; tập `{ B, S }` vẫn được giữ từ split trước. Hai entry tại ô gốc tương ứng `B → A B` và `S → A B`.

Mục đích: chứng minh xử lý chuỗi dài hơn ca tối thiểu, nhiều biến trong một ô, ô rỗng và bảo toàn kết quả của split trước.

**Dữ liệu nhập:**

![Ví dụ 6 — Văn phạm và chuỗi aaab gồm 4 token](<evidence/T20/test UI/example 6 4-token.png>)

**Kết quả:**

![Ví dụ 6 — Bảng 10 ô, 14 bước và inspector ô gốc](<evidence/T20/test UI/example 6 result.png>)

### 7.7. Kiểm tra nút Reset bước

Sử dụng văn phạm và chuỗi `ab` của ví dụ 1. Sau khi có kết quả, bấm **Xem toàn bộ** rồi **Reset bước**.

Ảnh minh chứng ghi nhận:

- Tiến độ trở về **Bước 0/3**.
- Cả ba ô hiển thị `—` và nhãn **Chưa xét**, không còn màu nguồn/đích của bước cuối.
- Ô đang chọn là `T[0, 1]`; inspector ghi `start = 0`, `length = 1`, đoạn `[1, 1]`, chuỗi con `a` và trạng thái Chưa xét.
- Inspector không còn danh sách luật của các bước đã thực hiện.
- Nút Trước và Reset bước bị vô hiệu hóa tại bước 0; Tiếp theo và Xem toàn bộ còn sử dụng được.

Mục đích: chứng minh thao tác đặt lại phần trình diễn, phân biệt trạng thái chưa xét với tập biến rỗng và cập nhật lại inspector.

![Reset bước — Bảng ab trở về 0/3, các ô chưa xét](<evidence/T20/test UI/test nut reset buoc.png>)

### 7.8. Kiểm tra bảng lớn 20 token

Sử dụng văn phạm:

```text
S -> AB
A -> a
B -> AB | b
```

Ký hiệu bắt đầu `S`; chuỗi gồm **19 ký tự a và một ký tự b ở cuối**, tổng 20 token. Có thể tạo và sao chép chuỗi bằng PowerShell:

```powershell
(('a' * 19) + 'b') | Set-Clipboard
```

Bấm **Chạy CYK** rồi **Xem toàn bộ** để đến cuối, không bấm từng bước qua 1.350 bước.

Ảnh minh chứng ghi nhận:

- Tiến độ **Bước 1.350/1.350**; theo kích thước 20 token, bảng có 210 ô.
- Ô gốc `T[0, 20]` chứa `{ B, S }`, trạng thái Đã xét.
- Bước cuối có `split = 19`, nguồn trái `T[0, 19]`, nguồn phải `T[19, 1]` và không ghi nhận thêm biến tại split này.
- Khung bảng có cả thanh cuộn dọc và ngang, giữ bảng lớn trong vùng hiển thị riêng.
- Nút Tiếp theo và Xem toàn bộ bị vô hiệu hóa khi đã đến cuối; Trước và Reset bước còn sử dụng được.

Mục đích: chứng minh hiển thị bảng lớn trong khung cuộn và khả năng xem toàn bộ mà không phải thao tác hàng nghìn lần. Ảnh thể hiện phần bảng đang nhìn thấy trong khung, không hiển thị đồng thời cả 210 ô.

![Bảng lớn 20 token — 1.350 bước và khung cuộn hai chiều](<evidence/T20/test UI/test bang lon 20 token.png>)

## 8. Kiểm thử tự động và ảnh kết quả

### 8.1. Lệnh chạy

```powershell
node --check app/static/js/cyk-table.js
node --check app/static/js/app.js
node --test tests/test_cyk_table_view.cjs
.\.venv\Scripts\python.exe -m pytest tests/test_cyk_table_ui.py -v
.\.venv\Scripts\python.exe -m pytest -q
git diff --check
```

Nếu phiên PowerShell chưa nhận Node:

```powershell
$env:Path += ";C:\Program Files\nodejs"
```

### 8.2. Kết quả đối chiếu trực tiếp từ ảnh

| Nhóm | Kết quả trong ảnh | File minh chứng |
| --- | --- | --- |
| Node | 12 tests, 12 pass, 0 fail, 0 skipped | `15-t20-node-tests-12-passed.png` |
| Pytest T20 | 15 passed trong 0.69s | `16-t20-ui-tests-15-passed.png` |
| Toàn bộ pytest | 772 passed trong 2.12s | `17-all-tests-772-passed.png` |

Số lượng test và thời gian trong bảng được đối chiếu trực tiếp với nội dung ba ảnh chụp.

**Test Node:**

![12 test Node đều đạt](evidence/T20/15-t20-node-tests-12-passed.png)

**Test tích hợp T20:**

![15 test T20 đều đạt](evidence/T20/16-t20-ui-tests-15-passed.png)

**Test toàn bộ dự án:**

![Toàn bộ dự án có 772 test đạt](evidence/T20/17-all-tests-772-passed.png)

### 8.3. Phạm vi kiểm thử

12 test Node kiểm tra:

- Không thay đổi input hoặc dùng chung mảng mutable.
- Bảng `ab`, tiến/lùi và trạng thái từng ô.
- Phân biệt chưa xét với ô đã xét rỗng; không để lộ trace tương lai.
- Thứ tự `length/start/split`, kể cả bước không thêm biến.
- Hoàn tác văn phạm mơ hồ mà vẫn giữ biến còn đóng góp.
- Trace đảo thứ tự và entry trùng.
- Giới hạn tiến/lùi và reset lặp.
- Xem toàn bộ tương đương tiến tuần tự, kể cả khi lùi lại.
- Epsilon và một token.
- Tọa độ tạo bảng tam giác.
- Mô hình 50 token không lưu snapshot cho từng bước.
- Từ chối bảng/trace không hợp lệ.

15 test pytest T20 gồm kiểm tra template, hai assets, 11 ca API và một test tích hợp gọi Node với dữ liệu API thật. Các ca API bao gồm ví dụ tối thiểu, kinh điển, biểu thức, epsilon được chấp nhận/từ chối, mơ hồ, chuỗi 20 token, terminal lạ, ô gốc rỗng, start `S0` và một token.

Lần gọi Node trong test tích hợp có 12 test mô hình cùng 11 test replay dữ liệu API. Đây là kiểm tra bên trong một test pytest; không cộng thêm vào con số 15 của pytest.

Kiểm tra cú pháp JavaScript và `git diff --check` đã đạt trong lần kiểm tra cục bộ trước đó; bộ ảnh hiện tại không có ảnh riêng cho hai lệnh này.

## 9. Tổng hợp những nội dung đã thực hiện

Phần minh chứng giao diện tập trung vào sáu ví dụ trên trình duyệt desktop, thao tác Reset bước và bảng lớn 20 token. Kết quả tự động được ghi riêng bằng ba ảnh chạy test.

| Nội dung đã thực hiện | Kết quả được ghi nhận | Căn cứ |
| --- | --- | --- |
| Bảng nhỏ `ab` | 3 ô, 3 bước, hai nguồn A/B và ô gốc S | Ví dụ 1 |
| Ví dụ kinh điển `baaba` | 15 ô, 25 bước, ô gốc chứa A/C/S | Ví dụ 2 |
| Văn phạm mơ hồ `aaaa` | 10 ô, 14 bước, 3 lựa chọn split ở ô gốc | Ví dụ 3 |
| Chuỗi `ax` | Ô token x và ô gốc rỗng, inspector giải thích không thêm biến | Ví dụ 4 |
| Chuỗi epsilon | 0 token, không có ô DP giả, cây T19 vẫn hiển thị | Ví dụ 5 |
| Chuỗi `aaab` | 10 ô, 14 bước, nhiều biến trong ô và bảo toàn kết quả từ split trước | Ví dụ 6 |
| Reset bước của ca `ab` | Trở về 0/3, cả ba ô Chưa xét và inspector được cập nhật | Mục 7.7 |
| Bảng 20 token | Đến 1.350/1.350 bằng Xem toàn bộ, khung có thanh cuộn hai chiều | Mục 7.8 |
| Kiểm thử mô hình JavaScript | 12 test đạt, bao gồm tiến/lùi/reset lặp và mô hình 50 token | Ảnh test Node |
| Kiểm thử tích hợp T20 | 15 test đạt với template, assets và dữ liệu API thật | Ảnh pytest T20 |
| Kiểm thử toàn dự án | 772 test đạt | Ảnh toàn bộ pytest |

Ảnh tĩnh thể hiện trạng thái tại thời điểm chụp. Tính đúng của hoàn tác nhiều đóng góp, thao tác lặp và các trạng thái trung gian được kiểm tra bằng test Node; tài liệu không suy ra toàn bộ trình tự thao tác chỉ từ ảnh trạng thái cuối.

## 10. Danh mục ảnh và mục đích sử dụng

Giữ nguyên toàn bộ 17 file đang có. Đường dẫn chứa khoảng trắng được đặt trong dấu `<...>` khi nhúng Markdown để ảnh hiển thị đúng.

| STT | File tương đối trong thư mục T20 | Mục đích |
| --- | --- | --- |
| 1 | `test UI/example 1- don gian.png` | Dữ liệu đầu vào ca ab |
| 2 | `test UI/example 1 result.png` | Bảng nhỏ, màu hai nguồn/đích và luật S → A B |
| 3 | `test UI/example 2 cyk kinh dien.png` | Dữ liệu đầu vào ca baaba |
| 4 | `test UI/example 2 result.png` | Bảng tam giác 15 ô, tập nhiều biến |
| 5 | `test UI/example 3-van-pham-mo-ho.png` | Dữ liệu đầu vào văn phạm mơ hồ |
| 6 | `test UI/example 3 result.png` | Nhiều lựa chọn split ở ô gốc |
| 7 | `test UI/example 4 chuoi bi tu choi.png` | Dữ liệu đầu vào chuỗi ax |
| 8 | `test UI/example 4 result.png` | Ô rỗng và chọn ô token x |
| 9 | `test UI/example 5 chuoi epsilon.png` | Dữ liệu đầu vào chuỗi epsilon |
| 10 | `test UI/example 5 result.png` | Không tạo ô DP giả; T19 vẫn có cây epsilon |
| 11 | `test UI/example 6 4-token.png` | Dữ liệu đầu vào chuỗi aaab, 4 token |
| 12 | `test UI/example 6 result.png` | Bảng 10 ô, 14 bước và bảo toàn tập biến từ split trước |
| 13 | `15-t20-node-tests-12-passed.png` | Kết quả 12 test Node |
| 14 | `16-t20-ui-tests-15-passed.png` | Kết quả 15 test T20 |
| 15 | `17-all-tests-772-passed.png` | Kết quả 772 test toàn dự án đạt |
| 16 | `test UI/test nut reset buoc.png` | Reset bảng ab về 0/3, các ô chưa xét và inspector cập nhật |
| 17 | `test UI/test bang lon 20 token.png` | Bảng 20 token ở 1.350/1.350 và khung cuộn hai chiều |

## 11. Bàn giao và giới hạn

Đã triển khai bảng tam giác, chọn ô, tiến/lùi/reset, xem toàn bộ, tô nguồn và hiển thị lý do thêm biến từ dữ liệu thật. Bộ minh chứng hiện tại có 6 cặp ảnh ví dụ, 2 ảnh Reset bước/bảng lớn và 3 ảnh test, tổng cộng 17 ảnh, khớp với nội dung tài liệu.

Trace chỉ ghi backpointer thành công nên phần trình diễn không mô tả từng lần thử luật thất bại. Khả năng xử lý bảng lớn còn phụ thuộc số ô, số biến và số backpointer; kết quả kiểm tra 20/50 token không phải cam kết cho mọi kích thước/văn phạm.

## 12. Tài liệu đối chiếu trong dự án

- `app/algorithms/cyk/`: bảng, trace và quy ước chỉ số.
- `app/routes.py`: hợp đồng phản hồi của `/api/cyk`.
- `docs/contributions/TV4/T18-backpointer.md`: backpointer và dựng cây.
- `docs/contributions/TV4/T19-parse-tree-ui.md`: giao diện cây và vòng đời kết quả.
- Bảng phân công T20: bảng tam giác, chọn ô, từng bước, xử lý trường hợp biên và bàn giao minh chứng.
