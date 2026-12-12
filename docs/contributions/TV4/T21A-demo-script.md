# T21A — Kịch bản demo 9 phút

Chuẩn bị ứng dụng local ở `http://127.0.0.1:5000`, mở sẵn file JFLAP và bộ ảnh trong [thư mục minh chứng T21](evidence/T21/) để dùng dự phòng. Dữ liệu chính dùng cùng một văn phạm, ký hiệu bắt đầu `S`:

```text
S -> a S b | ε
```

## 1. Thời lượng và thao tác

| Thời gian | Thao tác | Ý cần trình bày |
| --- | --- | --- |
| 0:00–1:00 | Giới thiệu giao diện và dữ liệu | Đầu vào là CFG, start và chuỗi; đầu ra có CNF, bảng, giải thích và cây |
| 1:00–2:00 | Nhập grammar trên, chuỗi `aabb`; bấm Phân tích CFG | Parser nhận biến S, terminal a/b, luật đệ quy và epsilon |
| 2:00–3:00 | Bấm Chuyển sang CNF, chỉ các bước đổi luật | Bảo toàn ngôn ngữ, loại epsilon/unit, thay terminal và nhị phân hóa; start mới có thể là S0 |
| 3:00–4:00 | Chạy CYK, Tiếp theo vài bước rồi Xem toàn bộ; chọn ô gốc và nút cây | 4 token, 10 ô, 14 bước; Accepted vì start CNF có trong ô đích; lá cây đọc thành aabb |
| 4:00–5:00 | Đổi chuỗi thành `aab`, Chạy CYK → Xem toàn bộ | Rejected vì số a/b không khớp; không giữ cây của ca trước; phần giải thích dùng dữ liệu thực tế |
| 5:00–6:00 | Xóa mũi tên thành `S a S b \| ε`, bấm Chạy CYK; sau đó sửa lại | Báo lỗi đúng dòng và gợi ý sửa; bảng/cây cũ được dọn; sửa đúng có thể chạy tiếp |
| 6:00–7:30 | Trình bày đối chứng JFLAP | Trên cửa sổ JFLAP: aabb Accept, aab Reject; ca epsilon tham chiếu bản ghi đối chứng Java |
| 7:30–9:00 | Nêu tích hợp, lỗi, giới hạn và kết quả test; tổng kết | Có timeout/giới hạn xử lý; 8 test Node T21A, 44 test tích hợp và toàn bộ 816 test pytest đạt; source và hướng dẫn đã chuẩn bị để TV1 kiểm tra tiếp |

## 2. Lời dẫn gợi ý

**Mở đầu:** “Phần này em trình bày ứng dụng tích hợp từ nhập văn phạm đến kết quả CYK và cây dẫn xuất. Em dùng ba tình huống: chuỗi được chấp nhận, chuỗi bị từ chối và văn phạm nhập sai.”

**Accepted:** “Văn phạm này sinh các chuỗi có số a bằng số b, a đứng trước b, và có cả chuỗi rỗng. Với aabb, ứng dụng chuyển văn phạm sang CNF rồi chạy CYK. Ô đích chứa ký hiệu bắt đầu của CNF nên chuỗi được chấp nhận. Khi chọn ô hoặc nút cây, mình xem được luật và cách chia đoạn.”

**Rejected:** “Em đổi thành aab. Chuỗi này có hai a nhưng chỉ một b nên không thuộc ngôn ngữ. Ứng dụng vẫn cho xem bảng và giải thích, đồng thời không giữ cây của kết quả trước.”

**Grammar sai:** “Em bỏ mũi tên. Đây là lỗi cú pháp, khác với chuỗi hợp lệ về cú pháp nhưng bị từ chối. Giao diện báo vị trí và gợi ý sửa; sau khi thêm lại mũi tên, em chạy tiếp mà không cần khởi động lại ứng dụng.”

**JFLAP:** “Em mở cùng văn phạm trên JFLAP và kiểm tra hai chuỗi. aabb được chấp nhận, aab bị từ chối, khớp với ứng dụng. Ngoài ra, em đã chạy bộ BruteParser của JFLAP qua Java để đối chứng thêm chuỗi rỗng; kết quả cũng khớp và được lưu trong bản ghi.”

**Kết:** “Phần kiểm thử đã đạt 8 test Node cho điều khiển request, 44 test tích hợp T21A và toàn bộ 816 test pytest của dự án. T21A tập trung bảo đảm luồng end-to-end ổn định và có thể trình diễn. Phần bàn giao ghi rõ cách chạy, test và các giới hạn để TV1 tiếp nhận thực hiện T21B.”

## 3. Đối chứng JFLAP khi trình bày

Mở [t21-anbn.jff](evidence/T21/jflap/t21-anbn.jff), chọn Input → Multiple Brute Force Parse, nhập `aabb` và `aab`, rồi bấm Run Inputs. Chỉ hai ca này được trình diễn trên cửa sổ JFLAP:

| Chuỗi | Kết quả trên cửa sổ JFLAP |
| --- | --- |
| aabb | Accept |
| aab | Reject |

Minh chứng thực tế: [ảnh JFLAP Accepted/Rejected](evidence/T21/10-jflap-test-accepted-rejected.png).

Ca epsilon được đối chứng riêng bằng **BruteParser trong JFLAP7.1.jar qua Java headless**. [Bản ghi gốc](evidence/T21/jflap/verification.json) chứa ba ca aabb, aab và epsilon, kết quả API tương ứng và stdout. Khi trình bày, phân biệt ảnh GUI hai ca với bản ghi Java ba ca. Ký hiệu lambda trong luật JFLAP tương ứng epsilon của ứng dụng.

## 4. Phương án dự phòng

Nếu server hoặc JFLAP gặp sự cố, dùng bộ ảnh đã chụp để tiếp tục trình bày:

1. Mở [ảnh Accepted](evidence/T21/01-demo-accepted.jpg), giải thích kết quả aabb.
2. Mở [ảnh bảng CYK](evidence/T21/02-demo-bang-cyk.jpg) và [ảnh cây](evidence/T21/03-demo-cay-dan-xuat.jpg), chỉ ô đích, điểm chia và dãy lá.
3. Mở [ảnh Rejected](evidence/T21/04-demo-rejected.jpg), giải thích vì sao aab bị từ chối.
4. Mở [ảnh grammar sai](evidence/T21/05-demo-grammar-sai.jpg) và [ảnh phục hồi](evidence/T21/06-phuc-hoi-sau-loi.jpg), trình bày cách báo lỗi và chạy lại sau khi sửa.
5. Mở [ảnh JFLAP hai ca](evidence/T21/10-jflap-test-accepted-rejected.png) để trình bày Accept/Reject; dùng [bản ghi Java](evidence/T21/jflap/verification.json) khi cần giải thích kết quả chuỗi rỗng.

Lưu các file trên máy trước buổi trình bày để mở được khi không có mạng hoặc server. Khi dùng phương án này, nói rõ đang trình bày ảnh kết quả đã chạy trước đó; các thao tác tiến/lùi và chọn ô được giải thích dựa trên ảnh.

Không dùng chuỗi dài làm phần demo chính. Với bảng lớn, dùng Xem toàn bộ thay vì bấm qua hàng nghìn bước. Có thể dùng `ε` hoặc `S -> SS | a` với `aaaa` khi cần trả lời thêm về trường hợp biên/mơ hồ.

## 5. Minh chứng kiểm thử khi được hỏi

Mở sẵn ba ảnh terminal đã chụp để trình bày kết quả; không cần chạy lại toàn bộ bộ test trong phần demo 9 phút.

| Nội dung | Kết quả trong ảnh | Ảnh minh chứng |
| --- | --- | --- |
| Xử lý request và phục hồi giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](evidence/T21/11-t21-node-8-passed.png) |
| Tích hợp T21A | 44 test pytest đạt | [12-t21-integration-44-passed.png](evidence/T21/12-t21-integration-44-passed.png) |
| Kiểm thử toàn dự án | 816 test pytest đạt | [13-all-tests-816-passed.png](evidence/T21/13-all-tests-816-passed.png) |

44 test T21A thuộc tổng 816 test pytest; một test T21A gọi bộ 8 test Node. Khi trả lời, nêu từng phạm vi và không cộng ba số thành tổng test độc lập. Bộ Node kiểm tra mã JavaScript với DOM/HTTP giả lập; các ảnh giao diện và thao tác demo minh chứng phần hiển thị thực tế. Đây là kết quả chạy trên máy cục bộ; việc TV1 tiếp nhận source và kết quả Docker/CI được xác nhận riêng trong [tài liệu bàn giao T21A](T21-tich-hop-docker.md).
