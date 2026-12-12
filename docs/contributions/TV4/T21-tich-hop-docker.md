# T21A — Tích hợp ứng dụng, xử lý lỗi và chuẩn bị demo

| Thông tin | Nội dung |
| --- | --- |
| Thành viên | TV4 — Vân |
| Nhánh | `feature/T21-tich-hop-docker` |
| Baseline | `59719313490b6e70dccc427bc2eb4b4eb9e9034b` trên develop, đã gồm PR #39 |
| Ngày thực hiện | 12/12/2026 |
| Trạng thái | Đã triển khai, kiểm tra cục bộ và chuẩn bị bộ bàn giao; chờ TV1 xác nhận tiếp nhận |
| Phạm vi | T21A: ứng dụng end-to-end, demo và bàn giao source cho TV1 thực hiện T21B |

T21 chính chỉ được đóng khi T21B cũng hoàn thành. Tên nhánh/file được giữ theo bảng phân công; tài liệu này không xác nhận Docker hoặc CI của T21B đã chạy thành công.

## 1. Yêu cầu và kết quả

| Yêu cầu T21A | Kết quả |
| --- | --- |
| Ghép UI → parser → CNF → validator → CYK → cây | Rà soát flow có sẵn, bổ sung gate validator trước CYK và kiểm tra dữ liệu xuyên suốt |
| Chuẩn hóa dữ liệu và xử lý lỗi | JSON sai kiểu trả 400; đầu vào vượt ngân sách trả 413; lỗi nội bộ trả JSON 500 và ghi log server; trình duyệt có timeout và phục hồi trạng thái |
| Demo Accepted, Rejected và grammar sai | Cùng grammar `S -> a S b \| ε`, lần lượt dùng aabb, aab và grammar thiếu mũi tên |
| Đối chứng JFLAP và bản dự phòng | Đã đối chứng aabb/aab trực tiếp trên cửa sổ JFLAP; chạy BruteParser qua Java khớp thêm ca epsilon, tổng 3/3 ca; có ảnh GUI, bản ghi JSON, file jff và bộ ảnh demo dự phòng |
| Bàn giao source, hướng dẫn chạy cho TV1 | Đã chuẩn bị các lệnh chạy/test, danh sách file và checklist tiếp nhận ở mục 10 |
| TV1 tiếp nhận và T21B hoàn thành | Chưa xác nhận; không đánh dấu hoàn tất thay cho người tiếp nhận |

## 2. Hiện trạng trước khi sửa

Baseline đã có parser, 5 bước CNF, validator, CYK, giải thích, bảng từng bước và cây. Kiểm tra baseline có 772 test pytest và 18 test Node đạt.

Tái hiện được lỗi JSON dạng mảng/chuỗi gửi vào `/api/parse`, `/api/cnf`, `/api/cyk` trả 500 INTERNAL_ERROR do gọi `.get()` trên dữ liệu không phải object. Giao diện chưa có timeout cho fetch/đọc JSON. README còn ghi chú chờ skeleton và checklist không phản ánh chức năng đã có.

## 3. Luồng dữ liệu sau tích hợp

1. Giao diện gửi grammar, start_symbol và word dưới dạng JSON object.
2. Route kiểm tra định dạng, kiểu dữ liệu và giới hạn ký tự hiện có.
3. Parser tạo Grammar hoặc trả lỗi có vị trí/gợi ý.
4. Với chuyển CNF/CYK: kiểm tra ngân sách tổ hợp epsilon và chạy pipeline loại epsilon → unit → vô ích → thay terminal → nhị phân hóa.
5. Kiểm tra số luật trung gian và validator CNF.
6. Với CYK: tách token thống nhất, kiểm tra giới hạn token trước chuyển đổi; sau chuyển đổi kiểm tra ngân sách CYK và chỉ chạy nếu validator đạt.
7. Kết quả CYK được dùng cho explanation, backpointer và cây; frontend render cùng dữ liệu đó.

Test tích hợp xác minh token giữa parse/CNF/CYK giống nhau, grammar CNF nhất quán, start dùng trong CYK là start của CNF và dãy lá của cây Accepted khớp chuỗi token.

## 4. Các sửa đổi chính

### 4.1. API

`APIInputError` phân biệt lỗi yêu cầu với lỗi chương trình. `_extract_payload()` yêu cầu JSON object, grammar/word là string, start_symbol là string hoặc null. Chuỗi rỗng hoặc grammar sai vẫn được báo theo parser/kiểm tra nghiệp vụ hiện có.

| Trường hợp | HTTP / mã API | Nhãn trên giao diện |
| --- | --- | --- |
| Không phải JSON, JSON hỏng, array/string/number/null thay cho object | 400 / INVALID_JSON | Yêu cầu không hợp lệ |
| Trường dữ liệu sai kiểu | 400 / INVALID_INPUT_TYPE | Sai kiểu dữ liệu |
| Grammar thiếu mũi tên | 400 / MISSING_ARROW | Thiếu mũi tên |
| Thiếu chuỗi để chạy CYK | 400 / EMPTY_WORD | Thiếu chuỗi kiểm tra |
| Vượt giới hạn ký tự | 413 / PAYLOAD_TOO_LARGE | Dữ liệu quá lớn |
| Vượt ngân sách chuyển đổi/CYK | 413 / PROCESSING_LIMIT_EXCEEDED | Dữ liệu vượt giới hạn trình diễn |
| Kết quả chuyển đổi chưa đạt CNF; không gọi CYK | 500 / CNF_VALIDATION_FAILED | Chuyển đổi CNF chưa thành công |
| Ngoại lệ nội bộ; chi tiết stack chỉ ghi log server | 500 / INTERNAL_ERROR | Lỗi máy chủ |

Giao diện hiển thị nhãn, thông báo và gợi ý bằng tiếng Việt. Mã API được giữ nguyên trong phản hồi và thuộc tính `title` để tra cứu kỹ thuật. Với mã chưa có nhãn, giao diện hiển thị “Lỗi chưa xác định” thay vì in mã gốc.

Lỗi `/api/cyk` tiếp tục có explanation, complexity và parse_tree null theo hợp đồng T19. Không trả stack trace hoặc dữ liệu chẩn đoán nội bộ ra giao diện.

### 4.2. Giới hạn trình diễn web

| Giới hạn | Giá trị và ý nghĩa |
| --- | --- |
| Ký tự grammar/word | Giữ giới hạn cũ 100.000/10.000 ký tự |
| Token CYK | Tối đa 60 token; `id` là một token dù có hai ký tự |
| Số luật CNF | Tối đa 2.000 luật ở đầu vào chuyển đổi và các bước trung gian được kiểm tra |
| Tổ hợp epsilon ước lượng | Tổng `2^k` theo số vị trí nullable mỗi RHS không quá 4.096; chặn trước removeEpsilon |
| Ngân sách CYK | `n^3 × max(1, số luật CNF) <= 5.000.000` |
| Thời gian chờ trình duyệt | 30 giây, bao phủ cả fetch và đọc JSON |

Đo API trước khi đặt giới hạn, cùng grammar mơ hồ `S -> SS | a`: 20 token khoảng 0,020s/250.356 byte; 40 token 0,118s/1.783.944 byte; 60 token 0,451s/5.880.328 byte. Đây là số đo một lần trên máy phát triển, không phải cam kết thời gian cho mọi grammar. Giới hạn giúp kiểm soát cả lượng trace/JSON gửi về UI.

Giới hạn đặt ở route web, không thay đổi các hàm thuật toán dùng trực tiếp trong Python. Hủy fetch ở trình duyệt không tự dừng phép tính server; ngân sách đầu vào là lớp kiểm tra riêng. Đây chưa phải cơ chế hard timeout cho tiến trình server hoặc hàng đợi tác vụ.

### 4.3. Frontend

- `submitAction()` dùng try/catch/finally, dọn timer và mở khóa nút sau thành công hoặc lỗi.
- Timeout phân biệt với hủy do sửa input/reset; hủy chủ động không hiện lỗi timeout.
- Giữ requestVersion: phản hồi cũ không render, không mở khóa hoặc xóa controller của request mới.
- Phản hồi không phải JSON, sai envelope hoặc lỗi renderer có thông báo và dọn bảng/cây.
- API trả lỗi nhưng danh sách errors rỗng vẫn có thông báo thay thế.
- Nhãn HTTP 500, 413 và lỗi đầu vào được phân biệt; mã kỹ thuật có nhãn tiếng Việt.
- Tăng phiên bản cache app.js thành `21a2`.

## 5. Source và tài liệu bàn giao

| File | Vai trò |
| --- | --- |
| `app/routes.py` | Kiểm tra payload, ngân sách, validator gate và log lỗi |
| `app/static/js/app.js` | Timeout, phục hồi và chống phản hồi cũ |
| `app/templates/index.html` | Phiên bản cache app.js |
| `tests/test_t21_integration.py` | 44 test T21A, gồm một test gọi Node |
| `tests/test_app_requests.cjs` | 8 test orchestration của app.js thật trong VM |
| `scripts/VerifyT21Jflap.java` | Gọi parser của JFLAP.jar; không cài lại thuật toán |
| `scripts/verify_t21_jflap.py` | So sánh JFLAP/API và lưu kết quả có hash |
| `README.md` | Hướng dẫn chạy/test và trạng thái mã nguồn hiện tại |
| [T21A-demo-script.md](T21A-demo-script.md) | Kịch bản và lời dẫn demo 9 phút |

## 6. Kiểm thử

Môi trường đã kiểm tra: Windows, Python 3.11.9, Node v26.15.0; đối chứng JFLAP bằng JDK 17.0.12.

```powershell
$env:Path += ";C:\Program Files\nodejs"
node --check app/static/js/app.js
node --check app/static/js/cyk-table.js
node --check app/static/js/parse-tree.js
node --test tests/test_app_requests.cjs
node --test tests/test_app_requests.cjs tests/test_cyk_table_view.cjs tests/test_parse_tree_view.cjs
.\.venv\Scripts\python.exe -m pytest tests/test_t21_integration.py -v
.\.venv\Scripts\python.exe -m pytest -q
git diff --check
```

Kết quả trong ba ảnh terminal đã chụp:

| Phạm vi kiểm thử | Kết quả thực tế | Minh chứng |
| --- | --- | --- |
| Điều khiển request của giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](evidence/T21/11-t21-node-8-passed.png) |
| Tích hợp T21A | 44 test pytest đạt trong 1,02 giây | [12-t21-integration-44-passed.png](evidence/T21/12-t21-integration-44-passed.png) |
| Toàn bộ bộ kiểm thử Python của dự án | 816 test pytest đạt trong 2,36 giây | [13-all-tests-816-passed.png](evidence/T21/13-all-tests-816-passed.png) |

44 test T21A nằm trong tổng 816 test pytest. Trong 44 test T21A có một test gọi bộ 8 test Node; không cộng các nhóm này thành tổng test độc lập. Lần kiểm tra gộp ba bộ Node của T19/T20/T21A trước đó đạt 26 test; ảnh 11 chỉ minh chứng riêng 8 test Node T21A. Thời gian trên là số đo của lần chạy trong ảnh, có thể khác khi chạy lại. Node là yêu cầu kiểm tra T21A: thiếu Node sẽ báo lỗi thay vì bỏ qua kiểm thử.

![T21A — 8 test Node đạt, không có test thất bại hoặc bị bỏ qua](evidence/T21/11-t21-node-8-passed.png)

![T21A — 44 test tích hợp pytest đạt](evidence/T21/12-t21-integration-44-passed.png)

![Toàn bộ dự án — 816 test pytest đạt](evidence/T21/13-all-tests-816-passed.png)

Các test mới bao phủ JSON sai kiểu/định dạng, kiểu trường, dữ liệu xuyên pipeline, chuỗi demo liên tiếp, giới hạn token/tổ hợp/số luật/công việc, chặn CYK khi validator fail và log ngoại lệ. Bộ Node dùng VM, DOM/HTTP giả lập để kiểm tra timeout/race của hàm submitAction thật; không thay thế kiểm tra trình duyệt.

Ca Node xử lý lỗi HTTP được bổ sung kiểm tra qua hàm `showErrors()` thật: tám mã ở bảng mục 4.1 đều tạo nhãn tiếng Việt đúng trong DOM, giữ thông báo/gợi ý và mở lại nút thao tác; mã chưa khai báo dùng nhãn dự phòng tiếng Việt. Tổng số test Node T21A vẫn là 8. Các ảnh terminal ghi nhận lần chạy tại thời điểm chụp.

Kiểm tra trình duyệt đã thực hiện trên một tiến trình Flask thử riêng ở cổng 5021:

| Ca | Kết quả quan sát |
| --- | --- |
| Parse → CNF → CYK với aabb | Accepted, 10 ô, 14 bước, cây 11 nút |
| Đổi thành aab | Rejected, 6 ô, 7 bước, không còn cây cũ |
| Grammar thiếu mũi tên | Báo đúng dòng/gợi ý, bảng/cây ẩn và nút chạy được mở lại |
| Sửa grammar đúng rồi chạy lại | Accepted trở lại mà không tải lại trang |
| Phản hồi giữ 31 giây | Sau 30 giây có thông báo timeout, aria-busy false, nút chạy mở lại |
| Phản hồi HTML thay JSON | Báo lỗi phản hồi, giao diện có thể thao tác tiếp |
| Chuỗi 61 token | Báo giới hạn 60 token bằng tiếng Việt |
| Phản hồi trễ 4 giây rồi đổi input | Kết quả cũ không xuất hiện lại; bảng/cây vẫn ẩn |

Trì hoãn/HTML lỗi và route chụp ảnh chỉ được thêm tạm trong tiến trình thử, không có trong source ứng dụng. Khi thử grammar sai/413, console có thể ghi HTTP 400/413 đúng như thiết kế; không xem đó là ngoại lệ JavaScript chưa xử lý.

## 7. Đối chứng JFLAP

Sử dụng cùng grammar `S -> a S b | ε` trong [t21-anbn.jff](evidence/T21/jflap/t21-anbn.jff), ký hiệu bắt đầu S. Có hai hình thức đối chứng:

- **Trên cửa sổ JFLAP 7.1:** mở file grammar, chọn Input → Multiple Brute Force Parse, nhập aabb và aab, bấm Run Inputs. Kết quả lần lượt là Accept và Reject, đã lưu ảnh thực tế.
- **Qua Java:** gọi trực tiếp `grammar.parse.BruteParser` trong JFLAP7.1.jar và so sánh với API ứng dụng cho ba ca aabb, aab và epsilon. Kết quả lưu trong verification.json.

| Chuỗi | JFLAP GUI | JFLAP qua Java | API ứng dụng | Kết luận |
| --- | --- | --- | --- | --- |
| aabb | Accept | Accepted | Accepted | Khớp cả hai cách đối chứng |
| aab | Reject | Rejected | Rejected | Khớp cả hai cách đối chứng |
| ε | — | Accepted | Accepted | Khớp đối chứng qua Java |

Ảnh GUI minh chứng hai chuỗi không rỗng; ca epsilon dùng bản ghi Java. Ký hiệu lambda trong luật JFLAP tương ứng epsilon của ứng dụng.

![JFLAP 7.1 — aabb được chấp nhận, aab bị từ chối](evidence/T21/10-jflap-test-accepted-rejected.png)

Bản ghi gốc: [verification.json](evidence/T21/jflap/verification.json). File có stdout thực tế, thời điểm, SHA-256 của jar và jff. Jar là công cụ ngoài repository, không chép vào source bàn giao.

Chạy lại trên Windows (đổi đường dẫn theo máy):

```powershell
.\.venv\Scripts\python.exe scripts/verify_t21_jflap.py --jar "C:\Users\khanh\Downloads\JFLAP7.1.jar" --java "C:\Program Files\Java\jdk-17\bin\java.exe"
```

Cần JDK hỗ trợ chạy Java source file. Trên máy kiểm tra, dùng đường dẫn JDK trực tiếp vì alias java của Oracle không chạy ổn định. Script dùng đường dẫn nguồn tương đối để tránh lỗi source launcher với đường dẫn Windows có dấu.

## 8. Demo và bản dự phòng

Ba ca chính và thời lượng nằm trong [kịch bản demo](T21A-demo-script.md). Ngôn ngữ demo là `a^n b^n`, n >= 0. Accepted và Rejected là kết quả membership; lỗi grammar là lỗi đầu vào, được trình bày riêng.

Phương án dự phòng sử dụng bộ ảnh giao diện đã chụp trong [thư mục minh chứng T21](evidence/T21/). Trước buổi trình bày, lưu thư mục này trên máy và mở sẵn các ảnh sau:

| Nội dung trình bày | Ảnh dự phòng |
| --- | --- |
| Accepted với aabb | [01-demo-accepted.jpg](evidence/T21/01-demo-accepted.jpg) |
| Bảng CYK và điểm chia | [02-demo-bang-cyk.jpg](evidence/T21/02-demo-bang-cyk.jpg) |
| Cây dẫn xuất của aabb | [03-demo-cay-dan-xuat.jpg](evidence/T21/03-demo-cay-dan-xuat.jpg) |
| Rejected với aab | [04-demo-rejected.jpg](evidence/T21/04-demo-rejected.jpg) |
| Grammar thiếu mũi tên | [05-demo-grammar-sai.jpg](evidence/T21/05-demo-grammar-sai.jpg) |
| Chạy lại thành công sau khi sửa lỗi | [06-phuc-hoi-sau-loi.jpg](evidence/T21/06-phuc-hoi-sau-loi.jpg) |

Nếu server hoặc công cụ trình diễn gặp sự cố, mở các ảnh theo thứ tự để tiếp tục giải thích đầu vào, kết quả và cách xử lý lỗi. Nêu rõ đây là ảnh kết quả đã chạy trước đó. Phần đối chứng JFLAP dùng [ảnh GUI hai ca](evidence/T21/10-jflap-test-accepted-rejected.png), [bản ghi verification.json](evidence/T21/jflap/verification.json) và [file grammar jff](evidence/T21/jflap/t21-anbn.jff).

## 9. Minh chứng

Thư mục có 13 ảnh: 9 ảnh giao diện ứng dụng, 1 ảnh đối chứng JFLAP và 3 ảnh kết quả kiểm thử. File grammar `.jff` và bản ghi `verification.json` được lưu riêng trong thư mục `jflap/`.

| Ảnh | Mục đích |
| --- | --- |
| [01-demo-accepted.jpg](evidence/T21/01-demo-accepted.jpg) | Kết luận Accepted và giải thích |
| [02-demo-bang-cyk.jpg](evidence/T21/02-demo-bang-cyk.jpg) | Bảng 4 token, 14 bước và inspector |
| [03-demo-cay-dan-xuat.jpg](evidence/T21/03-demo-cay-dan-xuat.jpg) | Cây CNF cho aabb |
| [04-demo-rejected.jpg](evidence/T21/04-demo-rejected.jpg) | Kết luận Rejected cho aab |
| [05-demo-grammar-sai.jpg](evidence/T21/05-demo-grammar-sai.jpg) | Lỗi thiếu mũi tên và gợi ý sửa |
| [06-phuc-hoi-sau-loi.jpg](evidence/T21/06-phuc-hoi-sau-loi.jpg) | Chạy thành công sau khi sửa lỗi |
| [07-timeout-30-giay.jpg](evidence/T21/07-timeout-30-giay.jpg) | Thông báo timeout thực tế |
| [08-phan-hoi-khong-json.jpg](evidence/T21/08-phan-hoi-khong-json.jpg) | Xử lý phản hồi không hợp lệ |
| [09-gioi-han-token.jpg](evidence/T21/09-gioi-han-token.jpg) | Chặn 61 token bằng thông báo rõ ràng |
| [10-jflap-test-accepted-rejected.png](evidence/T21/10-jflap-test-accepted-rejected.png) | Grammar và kết quả aabb Accept, aab Reject trực tiếp trên cửa sổ JFLAP |
| [11-t21-node-8-passed.png](evidence/T21/11-t21-node-8-passed.png) | 8 test Node T21A đạt: lỗi kết nối, JSON, timeout, hủy request, phản hồi cũ và phục hồi giao diện |
| [12-t21-integration-44-passed.png](evidence/T21/12-t21-integration-44-passed.png) | 44 test tích hợp T21A đạt, gồm hợp đồng API, pipeline, giới hạn xử lý và kiểm tra bộ Node |
| [13-all-tests-816-passed.png](evidence/T21/13-all-tests-816-passed.png) | Toàn bộ 816 test pytest của dự án đạt |

Ảnh thể hiện trạng thái tại thời điểm chụp. Các kết luận về trình tự và phản hồi cũ kết hợp với thao tác quan sát/test, không suy ra chỉ từ một ảnh tĩnh.

## 10. Hướng dẫn và checklist tiếp nhận cho TV1

Lấy nhánh/commit T21A sau khi TV4 push. Tạo venv Python 3.11, cài dependencies và bảo đảm Node có trong PATH:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run.py
```

Mở `http://127.0.0.1:5000`; dừng server cũ và Ctrl+F5 nếu cần. `PORT` và `FLASK_DEBUG` đọc từ biến môi trường; run.py không tự nạp file .env. Ví dụ PowerShell đổi cổng: `$env:PORT = "5001"`.

| Mục tiếp nhận | Trạng thái |
| --- | --- |
| Source T21A, hướng dẫn chạy/test/demo đã chuẩn bị | Đã chuẩn bị cục bộ |
| Commit bàn giao và URL PR | Chờ TV4 commit/push, cập nhật theo giá trị thực tế |
| TV1 checkout đúng commit, cài môi trường và chạy /health | Chờ TV1 xác nhận |
| TV1 chạy ba ca demo và bộ test | Chờ TV1 xác nhận |
| TV1 xác nhận tiếp nhận source để làm T21B | Chờ xác nhận; chưa coi là đã nhận |
| Docker/CI của bản bàn giao, T21B | TV1 tiếp tục thực hiện/xác nhận |

Lưu ý cho T21B: job test phải có Node.js vì test T21A không cho bỏ qua Node. Dockerfile hiện có chạy ứng dụng Python và healthcheck; không cần đưa JFLAP/JDK vào image chạy web. Quyết định đóng gói và smoke test runtime do TV1 tiếp tục xử lý.

TV1 có thể điền người nhận, ngày giờ, commit và kết quả vào PR hoặc tài liệu. Không đánh dấu T21A đã tiếp nhận hoặc T21 chính hoàn tất khi chưa có xác nhận đó.
