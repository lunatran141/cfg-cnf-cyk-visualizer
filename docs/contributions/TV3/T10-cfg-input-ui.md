# T10 - Giao Diện Nhập CFG, Ví Dụ Mẫu & Hiển Thị Lỗi Theo Dòng (Input Panel)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T10 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Hạng mục | UI & Tích hợp Backend API |
| Đầu ra | Input Panel (HTML/CSS/JS), API `/api/parse`, `/api/cnf`, `/api/cyk`, unit test, kịch bản demo, báo cáo `.md` |
| Nhánh GitHub | `feature/T10-cfg-input-ui` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Trạng thái | Hoàn thành (100%) |

---

## 2. Mục tiêu & Yêu cầu đáp ứng Rubric

1. **Form nhập CFG/chuỗi, ví dụ mẫu, nút chuyển CNF và chạy CYK:**
   - Bộ chọn 4 ví dụ mẫu trực quan (CYK kinh điển, CFG tổng quát có $\varepsilon$/unit/luật dài, Biểu thức số học có toán tử `+`, `*`, `id`, và Mẫu nhiều lỗi cú pháp để demo báo lỗi).
   - Thanh công cụ chèn nhanh ký hiệu `->`, `|`, `ε` tại vị trí con trỏ và bộ đếm số dòng trực tiếp.
   - Đủ 4 nút thao tác: **Phân tích CFG**, **Chuyển sang CNF**, **Chạy CYK**, **Xóa dữ liệu**.
2. **Validate bắt buộc, hiển thị lỗi đúng dòng và giữ lại input để người dùng sửa:**
   - Validate phía client (thiếu văn phạm CFG hoặc thiếu chuỗi khi chạy CYK) và phía server (qua `parseGrammar` của T02/T03).
   - Editor có cột số dòng (`#line-numbers`) đồng bộ cuộn với textarea và **tô đỏ đúng các dòng đang bị lỗi**.
   - Bảng lỗi hiển thị rõ: **Dòng, Cột, Mã lỗi, Nội dung dòng lỗi, Thông điệp và Gợi ý sửa**. Click vào từng lỗi tự động đưa con trỏ về đúng dòng cần sửa, giữ nguyên 100% nội dung người dùng đã nhập.
3. **Hiển thị grammar đã parse, trạng thái xử lý và hướng dẫn cú pháp ngắn:**
   - Thẻ trạng thái động (`Đang chờ dữ liệu`, `Đang xử lý...`, `Parse hợp lệ`, `Đã chuẩn hóa CNF`, `Sẵn sàng chạy CYK`, `Có N lỗi`).
   - Hiển thị thông số $S$, $|V|$, $|\Sigma|$, $|P|$, danh sách luật đã parse, chuỗi đã tách token (kèm cảnh báo nếu chuỗi chứa ký hiệu ngoài $\Sigma$).
   - Khu vực **Hướng dẫn cú pháp CFG nhanh** dạng thu gọn (`<details>`) ngay trong Input Panel.
4. **Kiểm tra với input dài, màn hình nhỏ, lỗi nhiều dòng và thao tác lặp:**
   - Các khung textarea, danh sách lỗi và kết quả đều hỗ trợ cuộn (`overflow: auto`), không vỡ bố cục khi có 35+ dòng.
   - Responsive đầy đủ trên desktop, tablet (`<= 880px`) và mobile (`<= 600px`).
   - Khóa nút bấm (`disabled`) trong lúc gọi API để tránh gửi trùng lặp khi người dùng thao tác nhanh/lặp nhiều lần.

---

## 3. Các file mã nguồn liên quan

- [`app/routes.py`](../../../app/routes.py): Bổ sung API `POST /api/parse`, `POST /api/cnf` (chạy pipeline T04 $\to$ T06 $\to$ T07 $\to$ T08 $\to$ T09), `POST /api/cyk`.
- [`app/templates/index.html`](../../../app/templates/index.html): Giao diện Input Panel và Result Panel.
- [`app/static/css/style.css`](../../../app/static/css/style.css): Style cho line-numbered editor, highlight dòng lỗi, error list, syntax guide và responsive layout.
- [`app/static/js/app.js`](../../../app/static/js/app.js): Logic nạp ví dụ, đồng bộ số dòng, chèn ký hiệu, validate client, gọi `fetch` API, click-to-focus dòng lỗi và render kết quả.
- [`tests/test_input_ui.py`](../../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.

---

## 4. Kịch bản Demo giao diện

Chạy ứng dụng local:
```powershell
.\.venv\Scripts\python.exe run.py
```
Sau đó mở trình duyệt tại `http://localhost:5000` và thực hiện lần lượt:

1. **Kịch bản 1 — Nạp ví dụ hợp lệ & Parse CFG:**
   - Chọn *Ví dụ 1: CYK kinh điển (CNF)* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Phân tích CFG**.
   - Kết quả: Trạng thái chuyển sang **Parse hợp lệ**, hiển thị $S, |V|, |\Sigma|, |P|$, danh sách luật và token `[b, a, a, b, a]`.
2. **Kịch bản 2 — Chuyển đổi CFG tổng quát sang CNF:**
   - Chọn *Ví dụ 2: CFG tổng quát (ε, unit, dài)* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Chuyển sang CNF**.
   - Kết quả: Hiển thị tóm tắt 5 bước chuyển đổi (T04 $\to$ T08), huy hiệu **Đạt chuẩn CNF** từ `validateCNF` (T09) và văn phạm CNF cuối cùng.
3. **Kịch bản 3 — Lỗi nhiều dòng & Giữ lại input để sửa:**
   - Chọn *Ví dụ 4: Mẫu nhiều lỗi cú pháp* $\to$ bấm **Nạp ví dụ** $\to$ bấm **Phân tích CFG**.
   - Kết quả: Các dòng 1–5 được đánh dấu do có lỗi cú pháp hoặc tham chiếu biến chưa khai báo (`A`, `B` ở dòng 1), trong đó các lỗi cú pháp chính nằm ở dòng 2–5. Bảng lỗi bên phải liệt kê chi tiết từng dòng + cột + gợi ý sửa. Click chuột hoặc nhấn **Enter/Space** vào từng lỗi $\to$ con trỏ nhảy thẳng về đúng dòng cần sửa mà không mất dữ liệu.
4. **Kịch bản 4 — Validate thiếu dữ liệu & Chuẩn bị CYK:**
   - Xóa chuỗi ở ô *Chuỗi cần kiểm tra* rồi bấm **Chạy CYK** $\to$ hiển thị lỗi bắt buộc ngay dưới ô chuỗi.
   - Nhập chuỗi chứa ký hiệu ngoài $\Sigma$ $\to$ hiển thị cảnh báo `"Chuỗi chứa ký hiệu ngoài Σ"`.
   - Nhập chuỗi hợp lệ hoặc `ε`, bấm **Chạy CYK** $\to$ chuẩn hóa CNF thành công và hiển thị rõ trạng thái *"CYK chưa tích hợp (đã chuẩn bị CNF)"* (**Lưu ý phạm vi:** T10 chỉ chuẩn bị dữ liệu đầu vào, CNF và token cho CYK; kết quả Accepted/Rejected và bảng DP thuộc T14 trở đi).
5. **Kịch bản 5 — Xóa kết quả cũ khi sửa input & Kiểm tra màn hình nhỏ (Responsive):**
   - Sửa bất kỳ ký tự nào trong văn phạm, ký hiệu bắt đầu hoặc chuỗi (hoặc nạp ví dụ khác) $\to$ kết quả cũ tự động ẩn đi và trạng thái chuyển sang `"Dữ liệu đã thay đổi — vui lòng chạy lại"`.
   - Mở DevTools (F12) chuyển về viewport `390x844` (Mobile) $\to$ bố cục tự xếp thành 1 cột, các nút thao tác dãn đủ chiều rộng, không xuất hiện thanh cuộn ngang toàn trang.

> **Lưu ý về phương pháp kiểm thử UI:** Các hành vi tương tác trình duyệt (click/Enter nhảy dòng lỗi, disable nút khi đang gọi API, xóa kết quả cũ khi sửa input, bố cục responsive `390×844`) được xác nhận qua **kiểm thử thủ công trên trình duyệt** kết hợp ảnh minh chứng trong thư mục `evidence/T10/`; các luồng HTML và API backend được kiểm thử tự động bằng Pytest.

---

## 5. Kết quả kiểm thử tự động

| STT | Hàm kiểm thử (`tests/test_input_ui.py`) | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| 1 | `test_home_page_contains_input_panel_elements` | Kiểm tra đầy đủ thành phần Input Panel trong HTML `/` | PASSED |
| 2 | `test_api_parse_valid_grammar` | `POST /api/parse` với CFG hợp lệ & tách token chuỗi | PASSED |
| 3 | `test_api_parse_multiline_errors_with_line_numbers` | Trả về đúng số dòng, cột, mã lỗi, gợi ý khi có nhiều lỗi | PASSED |
| 4 | `test_api_parse_empty_grammar` | Văn phạm rỗng trả về HTTP 400 | PASSED |
| 5 | `test_api_parse_operator_grammar_and_unknown_word_token` | Hỗ trợ `+`, `*`, `id` và cảnh báo ký hiệu lạ trong chuỗi | PASSED |
| 6 | `test_api_parse_long_input_grammar` | Văn phạm dài 36 biến xử lý ổn định | PASSED |
| 7 | `test_api_cnf_converts_general_cfg_and_validates` | `POST /api/cnf` chạy đủ 5 bước và đạt `validateCNF` | PASSED |
| 8 | `test_api_cnf_rejects_invalid_grammar` | `POST /api/cnf` báo lỗi đúng dòng khi CFG sai cú pháp | PASSED |
| 9 | `test_api_cyk_requires_word` | `POST /api/cyk` bắt buộc nhập chuỗi (hoặc `ε`) | PASSED |
| 10 | `test_api_cyk_accepts_valid_word_and_epsilon` | Hỗ trợ chuỗi `ε`, chuỗi thường và thao tác lặp | PASSED |
| 11 | `test_api_parse_invalid_start_symbol` | Báo lỗi 400 khi `start_symbol` không tồn tại | PASSED |
| 12 | `test_api_parse_non_json_payload` | Trả 400 JSON (`INVALID_JSON`) khi payload không phải JSON | PASSED |
| 13 | `test_api_rejects_oversized_payload` | Trả 413 JSON (`PAYLOAD_TOO_LARGE`) khi input quá giới hạn | PASSED |
| 14 | `test_api_cyk_unknown_terminal_warns` | `/api/cyk` gặp terminal lạ trả `ready_for_cyk=False` kèm cảnh báo | PASSED |
| 15 | `test_api_internal_error_returns_json` | Ngoại lệ nội bộ luôn trả 500 JSON (`INTERNAL_ERROR`), không trả HTML | PASSED |

Chạy kiểm thử thực tế:
```powershell
.\.venv\Scripts\pytest.exe tests/test_app.py tests/test_input_ui.py -v
# 19 passed

.\.venv\Scripts\pytest.exe -q
# 457 passed
```

### Ảnh minh chứng giao diện & kiểm thử
- Thư mục ảnh minh chứng: `docs/contributions/TV3/evidence/T10/`

![Giao diện phân tích CFG và lời giải CNF phần 1](evidence/T10/01-ui-parse-cnf_1.png)

![Giao diện lời giải chuyển đổi CNF phần 2](evidence/T10/01-ui-parse-cnf_2.png)

![Giao diện báo lỗi cú pháp nhiều dòng](evidence/T10/02-ui-multiline-errors.png)

![Kết quả chạy test T10 passed](evidence/T10/03-t10-tests-passed.png)

![Giao diện responsive trên màn hình mobile 390x844](evidence/T10/04-ui-mobile-390x844.png)

![PR #18 đã merge vào develop](evidence/T10/05-pr18-merged.png)

![GitHub Actions CI xanh](evidence/T10/06-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Tại sao cần validate cả ở client lẫn server?**
   - Validate ở client phản hồi tức thì khi thiếu trường bắt buộc (không tốn request mạng), còn validate ở server dùng trực tiếp `parseGrammar` (T02/T03) để đảm bảo quy tắc cú pháp CFG, mã lỗi và vị trí dòng/cột luôn thống nhất 100% với lõi thuật toán.
2. **Làm sao giữ lại input và nhảy đúng dòng lỗi khi người dùng sửa?**
   - Form sử dụng `event.preventDefault()` kết hợp `fetch()` bất đồng bộ thay vì reload trang, nên nội dung textarea không bao giờ bị xóa. Khi click vào một lỗi ở dòng `L`, JS tính offset ký tự đầu dòng `L` trong chuỗi `textarea.value` rồi gọi `setSelectionRange` và cập nhật `scrollTop`.
