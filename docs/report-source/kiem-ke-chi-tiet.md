# T24 - Kiểm kê chi tiết tài liệu nguồn

Báo cáo hỗ trợ rà soát tám tiêu chí nội dung.

Kết quả dò từ khóa chỉ dùng để xác định vị trí cần đọc, không thay thế đánh giá nội dung.


## TV1 - T01-kien-truc-skeleton-docker

Nguồn: [T01-kien-truc-skeleton-docker.md](../contributions/TV1/T01-kien-truc-skeleton-docker.md).

Số dòng: 576.

### Danh sách đề mục

- Dòng 1: T01 Kiến trúc, GitHub, Flask Skeleton và Docker
- Dòng 3: 1. Thông tin task
- Dòng 16: 2. Mục tiêu
- Dòng 36: 3. Phạm vi thực hiện
- Dòng 38: 3.1. Trong phạm vi
- Dòng 50: 3.2. Ngoài phạm vi
- Dòng 61: 4. Công nghệ sử dụng
- Dòng 78: 5. Kiến trúc tổng thể
- Dòng 105: 6. Cấu trúc repository
- Dòng 149: Ý nghĩa các thư mục chính
- Dòng 163: 7. Module contract dự kiến
- Dòng 167: 7.1. Grammar
- Dòng 176: 7.2. Parser CFG
- Dòng 186: 7.3. Chuyển đổi CNF
- Dòng 196: 7.4. Thuật toán CYK
- Dòng 206: 7.5. Giao diện
- Dòng 212: 8. Flask application skeleton
- Dòng 214: 8.1. Application factory
- Dòng 225: 8.2. Blueprint
- Dòng 245: 8.3. Giao diện skeleton
- Dòng 262: 9. Quản lý cấu hình
- Dòng 278: 10. Git workflow
- Dòng 298: Quy ước commit
- Dòng 309: Quy tắc bảo vệ nhánh
- Dòng 323: 11. Kiểm thử
- Dòng 346: Các trường hợp biên đã kiểm tra
- Dòng 355: 12. Docker
- Dòng 357: 12.1. Mục tiêu
- Dòng 361: 12.2. Thiết kế Dockerfile
- Dòng 374: 12.3. Build image
- Dòng 386: 12.4. Chạy container
- Dòng 403: 13. GitHub Actions CI
- Dòng 414: `test`
- Dòng 422: `docker-build`
- Dòng 437: 14. Cách chạy dự án
- Dòng 439: 14.1. Chạy local
- Dòng 454: 14.2. Chạy test
- Dòng 460: 14.3. Chạy Docker
- Dòng 469: 15. Kết quả đạt được
- Dòng 486: 16. Lỗi gặp phải và cách xử lý
- Dòng 488: Docker Engine chưa chạy
- Dòng 494: Chạy container trước khi build image
- Dòng 500: Thư mục `.venv` xuất hiện trong Git
- Dòng 506: Cài Flask bị hủy
- Dòng 514: 17. Hạn chế hiện tại
- Dòng 525: 18. Hướng phát triển
- Dòng 539: 19. Nội dung cần nắm khi bảo vệ
- Dòng 558: 20. Minh chứng cần bổ sung
- Dòng 574: 21. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 1.

- Dòng 227: `app/routes.py` định nghĩa `main_bp` để tách route khỏi phần khởi tạo ứng dụng.

#### Input / Output

Số vị trí có từ khóa: 4.

- Dòng 12: | Đầu ra | Cấu trúc repository, module contract, khung ứng dụng, Docker image chạy cổng 5000 và CI |
- Dòng 163: ## 7. Module contract dự kiến
- Dòng 254: - Khu vực hiển thị dữ liệu đầu vào.
- Dòng 545: 3. Hợp đồng input/output giữa parser, CNF, CYK và UI.

#### Thuat toan

Số vị trí có từ khóa: 12.

- Dòng 32: T01 không cài đặt parser CFG, chuyển đổi CNF hoặc thuật toán CYK. Các chức năng đó được phát triển ở những task chuyên biệt sau.
- Dòng 54: - Cài đặt thuật toán CYK.
- Dòng 57: - Đánh giá hiệu năng thuật toán.
- Dòng 80: Ứng dụng sử dụng kiến trúc module, trong đó giao diện, route, thuật toán, model, service và kiểm thử được tách riêng.
- Dòng 101: Trong T01, các module thuật toán mới được tạo vị trí trong kiến trúc, chưa chứa cài đặt thuật toán thật.
- Dòng 152: - `app/algorithms/cyk`: chứa thuật toán CYK và cấu trúc trace.
- Dòng 196: ### 7.4. Thuật toán CYK
- Dòng 208: Giao diện chỉ sử dụng dữ liệu trả về từ service; không cài thuật toán trực tiếp trong JavaScript.
- Dòng 474: - Cấu trúc module đã sẵn sàng cho các task thuật toán.
- Dòng 516: - Giao diện mới là skeleton, chưa sử dụng dữ liệu thuật toán thật.
- Dòng 520: - Test mới kiểm tra phần khung Flask, chưa kiểm thử thuật toán.
- Dòng 533: - Bổ sung test thuật toán, test tích hợp và đo hiệu năng.

#### Ma nguon

Số vị trí có từ khóa: 20.

- Dòng 23: - Tách mã nguồn theo module để giảm xung đột khi làm việc nhóm.
- Dòng 32: T01 không cài đặt parser CFG, chuyển đổi CNF hoặc thuật toán CYK. Các chức năng đó được phát triển ở những task chuyên biệt sau.
- Dòng 54: - Cài đặt thuật toán CYK.
- Dòng 71: | Quản lý mã nguồn | Git và GitHub |
- Dòng 101: Trong T01, các module thuật toán mới được tạo vị trí trong kiến trúc, chưa chứa cài đặt thuật toán thật.
- Dòng 216: Hàm `create_app()` trong `app/__init__.py` chịu trách nhiệm:
- Dòng 227: `app/routes.py` định nghĩa `main_bp` để tách route khỏi phần khởi tạo ứng dụng.
- Dòng 306: | `refactor` | Tái cấu trúc code |
- Dòng 325: File `tests/test_app.py` có bốn test:
- Dòng 368: 4. Sao chép mã nguồn.
- Dòng 372: 8. Chạy ứng dụng bằng `python run.py`.
- Dòng 416: - Checkout mã nguồn.

#### Kiem thu

Số vị trí có từ khóa: 12.

- Dòng 27: - Viết bộ test đầu tiên bằng Pytest.
- Dòng 45: - Pytest cho ứng dụng Flask.
- Dòng 68: | Kiểm thử | Pytest 9.2.0 |
- Dòng 80: Ứng dụng sử dụng kiến trúc module, trong đó giao diện, route, thuật toán, model, service và kiểm thử được tách riêng.
- Dòng 157: - `tests`: chứa các bộ kiểm thử tự động.
- Dòng 323: ## 11. Kiểm thử
- Dòng 383: - Image ID tại thời điểm kiểm thử: `2264a35d19b2`.
- Dòng 420: - Chạy Pytest.
- Dòng 510: **Cách xử lý:** Kích hoạt lại `.venv`, cài Flask và Pytest riêng, sau đó kiểm tra import.
- Dòng 520: - Test mới kiểm tra phần khung Flask, chưa kiểm thử thuật toán.
- Dòng 552: 10. Cách GitHub Actions chạy Pytest và build Docker.
- Dòng 563: - [ ] Kết quả `4 passed` của Pytest.

#### Edge case

Số vị trí có từ khóa: 2.

- Dòng 346: ### Các trường hợp biên đã kiểm tra
- Dòng 514: ## 17. Hạn chế hiện tại

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `.github/workflows/ci.yml`
- `app/__init__.py`
- `app/routes.py`
- `python run.py`
- `tests/test_app.py`

## TV1 - T11-cnf-rule-index

Nguồn: [T11-cnf-rule-index.md](../contributions/TV1/T11-cnf-rule-index.md).

Số dòng: 208.

### Danh sách đề mục

- Dòng 1: T11 - Lập chỉ mục luật CNF cho thuật toán CYK
- Dòng 3: 1. Thông tin task
- Dòng 10: 2. Mục tiêu
- Dòng 21: 3. Hợp đồng đầu vào và đầu ra
- Dòng 23: Đầu vào
- Dòng 35: Đầu ra
- Dòng 57: 4. Ví dụ
- Dòng 84: 5. Pseudocode
- Dòng 106: 6. Độ phức tạp
- Dòng 128: 7. File thay đổi
- Dòng 135: 8. Kiểm thử
- Dòng 171: 9. Liên hệ với các task tiếp theo
- Dòng 177: 10. Hạn chế
- Dòng 184: 11. Kết quả thực tế
- Dòng 191: 12. Minh chứng
- Dòng 202: Test riêng T11
- Dòng 206: Toàn bộ test dự án

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 10.

- Dòng 8: - Đầu ra: `buildCNFIndex`, kiểm thử chỉ mục và tài liệu mô tả
- Dòng 21: ## 3. Hợp đồng đầu vào và đầu ra
- Dòng 23: ### Đầu vào
- Dòng 32: Grammar sai CNF bị từ chối bằng `ValueError` kèm mã vi phạm. Đầu vào không
- Dòng 35: ### Đầu ra
- Dòng 54: `Grammar` đầu vào. Luật `S -> ε` không được đưa vào hai chỉ mục vì nó không
- Dòng 122: Việc sắp xếp chỉ được thực hiện trong `to_dict()` để tạo output ổn định phục
- Dòng 144: 6. Grammar đầu vào không bị thay đổi.
- Dòng 150: 12. Kiểu đầu vào sai bị từ chối.
- Dòng 151: 13. Alias `buildCNFIndex` tương thích với tên đầu ra trong bảng phân công.

#### Thuat toan

Số vị trí có từ khóa: 4.

- Dòng 1: # T11 - Lập chỉ mục luật CNF cho thuật toán CYK
- Dòng 12: Thuật toán CYK phải tra cứu nhiều lần hai loại luật CNF:
- Dòng 84: ## 5. Pseudocode
- Dòng 153: 15. Tích hợp thực tế từ parser qua toàn bộ pipeline T04–T09 đến T11.

#### Ma nguon

Số vị trí có từ khóa: 5.

- Dòng 45: hai property alias `terminalIndex` và `pairIndex`. Code Python mới vẫn nên ưu
- Dòng 84: ## 5. Pseudocode
- Dòng 130: - `app/algorithms/cyk/rule_index.py`: mô hình `CNFRuleIndex` và hàm tạo chỉ mục.
- Dòng 131: - `app/algorithms/cyk/__init__.py`: export API cho các task CYK tiếp theo.
- Dòng 132: - `tests/test_cnf_rule_index.py`: unit test của T11.

#### Kiem thu

Số vị trí có từ khóa: 9.

- Dòng 8: - Đầu ra: `buildCNFIndex`, kiểm thử chỉ mục và tài liệu mô tả
- Dòng 135: ## 8. Kiểm thử
- Dòng 186: - Test riêng T11: `24 passed`.
- Dòng 187: - Toàn bộ dự án tại lần kiểm chứng lại: `816 passed`.
- Dòng 195: - `01-t11-tests-passed.png`: kết quả chạy test riêng T11.
- Dòng 196: - `02-all-tests-passed.png`: kết quả chạy toàn bộ test dự án.
- Dòng 198: - `04-github-actions-passed.png`: bổ sung sau khi GitHub Actions chạy xanh.
- Dòng 204: ![T11 - 24 test passed](../contributions/TV1/evidence/T11/01-t11-tests-passed.png)
- Dòng 208: ![Toàn bộ dự án - 816 test passed](../contributions/TV1/evidence/T11/02-all-tests-passed.png)

#### Edge case

Số vị trí có từ khóa: 3.

- Dòng 30: - Ngoại lệ `S -> ε` khi thỏa điều kiện CNF.
- Dòng 146: 8. Ngoại lệ `S -> ε` không được lập chỉ mục.
- Dòng 177: ## 10. Hạn chế

#### Do phuc tap

Số vị trí có từ khóa: 3.

- Dòng 106: ## 6. Độ phức tạp
- Dòng 112: - Bộ nhớ bổ sung: `O(|P|)` trong trường hợp tổng quát.
- Dòng 182: - Hiệu năng tra cứu `O(1)` là độ phức tạp trung bình của bảng băm Python.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cyk/__init__.py`
- `app/algorithms/cyk/rule_index.py`
- `tests/test_cnf_rule_index.py`

## TV1 - T13-cyk-init

Nguồn: [T13-cyk-init.md](../contributions/TV1/T13-cyk-init.md).

Số dòng: 131.

### Danh sách đề mục

- Dòng 1: T13 - Khởi tạo bảng CYK và cấu trúc trace
- Dòng 3: 1. Thông tin task
- Dòng 10: 2. Nội dung thực hiện
- Dòng 16: Cấu trúc bảng
- Dòng 38: Khởi tạo hàng cơ sở
- Dòng 51: Trace model
- Dòng 69: 3. Trường hợp biên
- Dòng 87: 4. API bàn giao cho T14
- Dòng 100: 5. Kiểm thử
- Dòng 116: 6. Minh chứng
- Dòng 125: Test riêng T13
- Dòng 129: Toàn bộ test dự án

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 3.

- Dòng 8: - Đầu ra: bảng DP tam giác, hàng cơ sở và trace model cho CYK
- Dòng 79: - Grammar và danh sách token đầu vào không bị thay đổi.
- Dòng 109: - dữ liệu đầu vào sai kiểu và tọa độ ô ngoài phạm vi.

#### Thuat toan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Ma nguon

Số vị trí có từ khóa: 4.

- Dòng 12: T13 tạo nền tảng để T14 cài đặt ba vòng lặp `length/start/split` của thuật
- Dòng 84: `app/services/tokenizer.py` trước khi gọi `initialize_cyk`. Hàm tiện ích
- Dòng 102: Bộ test `tests/test_cyk_initialization.py` bao phủ:
- Dòng 111: Kết quả kiểm tra tại thời điểm hoàn thành code:

#### Kiem thu

Số vị trí có từ khóa: 5.

- Dòng 100: ## 5. Kiểm thử
- Dòng 113: - Test riêng T13: **23 passed**.
- Dòng 114: - Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.
- Dòng 127: ![23 test T13 đã chạy thành công](../contributions/TV1/evidence/T13/01-t13-tests-passed.png)
- Dòng 131: ![816 test của dự án đã chạy thành công](../contributions/TV1/evidence/T13/02-all-tests-passed.png)

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 69: ## 3. Trường hợp biên

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/25

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/services/tokenizer.py`
- `tests/test_cyk_initialization.py`

## TV1 - T14-cyk-core

Nguồn: [T14-cyk-core.md](../contributions/TV1/T14-cyk-core.md).

Số dòng: 102.

### Danh sách đề mục

- Dòng 1: T14 - Thuật toán CYK hoàn chỉnh
- Dòng 3: 1. Thông tin task
- Dòng 11: 2. Thuật toán
- Dòng 36: 3. Trace và văn phạm mơ hồ
- Dòng 43: 4. Tokenizer và token không có producer
- Dòng 55: 5. Độ phức tạp
- Dòng 63: 6. Trường hợp kiểm thử
- Dòng 74: 7. File thay đổi
- Dòng 83: 8. Minh chứng
- Dòng 92: Test riêng T14
- Dòng 96: Toàn bộ test dự án
- Dòng 100: Bảng CYK thực tế cho chuỗi baaba

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 1.

- Dòng 8: - Đầu ra: `runCYK` hoàn chỉnh, bảng DP và trace/backpointer

#### Thuat toan

Số vị trí có từ khóa: 2.

- Dòng 1: # T14 - Thuật toán CYK hoàn chỉnh
- Dòng 11: ## 2. Thuật toán

#### Ma nguon

Số vị trí có từ khóa: 4.

- Dòng 76: - `app/algorithms/cyk/core.py`
- Dòng 77: - `app/algorithms/cyk/initialization.py`
- Dòng 78: - `app/algorithms/cyk/__init__.py`
- Dòng 79: - `tests/test_cyk_core.py`

#### Kiem thu

Số vị trí có từ khóa: 5.

- Dòng 63: ## 6. Trường hợp kiểm thử
- Dòng 85: - [x] Test riêng T14: **27 passed**.
- Dòng 86: - [x] Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.
- Dòng 94: ![27 test T14 chạy thành công](../contributions/TV1/evidence/T14/01-t14-tests-passed.png)
- Dòng 98: ![816 test của dự án chạy thành công](../contributions/TV1/evidence/T14/02-all-tests-passed.png)

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 3.

- Dòng 55: ## 5. Độ phức tạp
- Dòng 60: `O(n³ · m² · k)`. Bộ nhớ bảng là `O(n² · |V|)` trong trường hợp xấu nhất,
- Dòng 61: cộng thêm bộ nhớ trace/backpointer.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cyk/__init__.py`
- `app/algorithms/cyk/core.py`
- `app/algorithms/cyk/initialization.py`
- `tests/test_cyk_core.py`

## TV1 - T15-test-cnf

Nguồn: [T15-test-cnf.md](../contributions/TV1/T15-test-cnf.md).

Số dòng: 132.

### Danh sách đề mục

- Dòng 1: T15 - Báo cáo kiểm thử tích hợp CFG → CNF
- Dòng 3: 1. Thông tin task
- Dòng 11: 2. Phạm vi kiểm thử
- Dòng 27: 3. Trường hợp được bao phủ
- Dòng 43: 4. Idempotence và bảo toàn ngôn ngữ
- Dòng 57: 5. Kết quả tự động
- Dòng 64: Lỗi và khoảng trống
- Dòng 71: 6. Đối chiếu JFLAP
- Dòng 107: 7. Minh chứng
- Dòng 117: Test riêng T15
- Dòng 121: Toàn bộ test dự án
- Dòng 125: Output pipeline thực tế
- Dòng 129: Đối chiếu CNF bằng JFLAP 7.1

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 6.

- Dòng 8: - Đầu ra: bộ test tích hợp và báo cáo chất lượng pipeline CNF
- Dòng 40: - Grammar đầu vào không bị thay đổi sau từng hàm chuyển đổi.
- Dòng 45: Pipeline được chạy lần hai trên output CNF của lần đầu. Test yêu cầu:
- Dòng 49: - output tiếp tục vượt qua `validateCNF`;
- Dòng 125: ### Output pipeline thực tế
- Dòng 127: ![Pipeline CFG sang CNF thành công](../contributions/TV1/evidence/T15/03-cnf-pipeline-output.png)

#### Thuat toan

Số vị trí có từ khóa: 6.

- Dòng 8: - Đầu ra: bộ test tích hợp và báo cáo chất lượng pipeline CNF
- Dòng 9: - File test chính: `tests/test_cnf_pipeline_integration.py`
- Dòng 39: - Tính xác định của báo cáo pipeline.
- Dòng 45: Pipeline được chạy lần hai trên output CNF của lần đầu. Test yêu cầu:
- Dòng 125: ### Output pipeline thực tế
- Dòng 127: ![Pipeline CFG sang CNF thành công](../contributions/TV1/evidence/T15/03-cnf-pipeline-output.png)

#### Ma nguon

Số vị trí có từ khóa: 1.

- Dòng 9: - File test chính: `tests/test_cnf_pipeline_integration.py`

#### Kiem thu

Số vị trí có từ khóa: 9.

- Dòng 1: # T15 - Báo cáo kiểm thử tích hợp CFG → CNF
- Dòng 11: ## 2. Phạm vi kiểm thử
- Dòng 59: - Test riêng T15: **28 passed / 0 failed — Pass rate 100%**.
- Dòng 60: - Toàn bộ dự án tại lần kiểm chứng lại: **816 passed / 0 failed — Pass rate 100%**.
- Dòng 66: - Không phát hiện lỗi sản phẩm mới trong phạm vi kiểm thử tự động.
- Dòng 109: - [x] Test riêng T15 chạy thành công (`28 passed`).
- Dòng 110: - [x] Toàn bộ test dự án chạy thành công (`816 passed`).
- Dòng 119: ![Minh chứng test tích hợp CNF chạy thành công](../contributions/TV1/evidence/T15/01-t15-tests-passed.png)
- Dòng 123: ![Minh chứng toàn bộ test dự án chạy thành công](../contributions/TV1/evidence/T15/02-all-tests-passed.png)

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 1.

- Dòng 82: Kết quả của chương trình (theo chuẩn Hopcroft, không cần tạo `S0` vì văn phạm không sinh `ε`):

### Nguồn tham khảo được nhắc đến

- Dòng 82: Kết quả của chương trình (theo chuẩn Hopcroft, không cần tạo `S0` vì văn phạm không sinh `ε`):

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `tests/test_cnf_pipeline_integration.py`

## TV1 - T21B-docker-ci

Nguồn: [T21B-docker-ci.md](../contributions/TV1/T21B-docker-ci.md).

Số dòng: 179.

### Danh sách đề mục

- Dòng 1: T21B — Kiểm chứng Docker runtime và hoàn thiện CI
- Dòng 3: 1. Thông tin chung
- Dòng 13: 2. Mục tiêu
- Dòng 25: 3. Môi trường kiểm chứng
- Dòng 35: 4. Kiểm chứng Docker runtime
- Dòng 37: 4.1. Build image
- Dòng 47: 4.2. Khởi chạy container
- Dòng 63: 4.3. Kiểm tra health API
- Dòng 78: 5. Kiểm chứng chức năng trong container
- Dòng 86: 5.1. Chuỗi được chấp nhận
- Dòng 92: 5.2. Chuỗi bị từ chối
- Dòng 100: 5.3. Dữ liệu văn phạm không hợp lệ
- Dòng 112: 5.4. Phục hồi sau lỗi
- Dòng 118: 6. Kết quả kiểm thử
- Dòng 120: 6.1. Kiểm thử Python
- Dòng 130: 6.2. Kiểm thử JavaScript
- Dòng 140: 7. Cập nhật CI
- Dòng 153: 8. Đánh giá kết quả T21A
- Dòng 168: 9. Hạn chế và công việc còn lại
- Dòng 175: 10. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 2.

- Dòng 114: Sau khi sửa văn phạm về dạng hợp lệ và chạy lại chuỗi `aabb`, hệ thống tiếp tục trả về `Accepted` mà không cần tải lại trang. Điều này xác nhận lỗi đầu vào không làm giao diện bị khóa hoặc làm hỏng trạng thái của lần chạy tiếp theo.
- Dòng 163: - Hệ thống phục hồi được sau lỗi đầu vào.

#### Thuat toan

Số vị trí có từ khóa: 1.

- Dòng 108: Hệ thống không chạy thuật toán với dữ liệu sai, thông báo đúng vị trí lỗi tại dòng 1, cột 1, phân loại lỗi là `Thiếu mũi tên` và đưa ra gợi ý cú pháp hợp lệ.

#### Ma nguon

Số vị trí có từ khóa: 2.

- Dòng 32: - Node.js trên CI: `22`
- Dòng 144: 1. Cài đặt Node.js 22 bằng `actions/setup-node@v4`.

#### Kiem thu

Số vị trí có từ khóa: 12.

- Dòng 23: 7. Chạy đầy đủ kiểm thử Python và JavaScript trên CI.
- Dòng 118: ## 6. Kết quả kiểm thử
- Dòng 120: ### 6.1. Kiểm thử Python
- Dòng 126: Kết quả: `816 passed in 2.86s`.
- Dòng 128: Minh chứng: [07-python-816-passed.png](../contributions/TV1/evidence/T21B/07-python-816-passed.png)
- Dòng 130: ### 6.2. Kiểm thử JavaScript
- Dòng 136: Kết quả: `26` kiểm thử đạt, `0` kiểm thử thất bại.
- Dòng 138: Minh chứng: [08-node-26-passed.png](../contributions/TV1/evidence/T21B/08-node-26-passed.png)
- Dòng 145: 2. Chạy kiểm thử JavaScript bằng `node --test tests/*.cjs`.
- Dòng 146: 3. Chạy kiểm thử Python bằng `python -m pytest -v`.
- Dòng 164: - Toàn bộ kiểm thử Python và JavaScript đều vượt qua.
- Dòng 177: T21B đã hoàn thành kiểm chứng Docker runtime trên máy cục bộ và bổ sung kiểm thử JavaScript vào CI. Docker image, container, health check, giao diện, API và quy trình CFG → CNF → CYK đều hoạt động đúng. Bộ kiểm thử đạt `816/816` kiểm thử Python và `26/26` kiểm thử JavaScript.

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 168: ## 9. Hạn chế và công việc còn lại

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `.github/workflows/ci.yml`
- `node --test tests/*.cjs`

## TV2 - T04-remove-epsilon

Nguồn: [T04-remove-epsilon.md](../contributions/TV2/T04-remove-epsilon.md).

Số dòng: 456.

### Danh sách đề mục

- Dòng 1: T04 — Tìm biến Nullable và Loại bỏ luật sinh ε (`removeEpsilon`)
- Dòng 3: 1. Thông tin task
- Dòng 18: 2. Mục tiêu và phạm vi
- Dòng 20: 2.1. Mục tiêu
- Dòng 28: 2.2. Phạm vi
- Dòng 39: 3. Cơ sở lý thuyết (R05)
- Dòng 41: 3.1. Luật sinh ε và biến Nullable
- Dòng 57: 3.2. Vai trò trong pipeline chuyển CFG → CNF (liên kết R10)
- Dòng 77: 3.3. Định lý bảo toàn ngôn ngữ
- Dòng 97: 4. Mô hình dữ liệu và Input/Output
- Dòng 99: 4.1. Input và Output
- Dòng 110: 4.2. Cấu trúc log (`EpsilonStepLog` và `RuleChange`)
- Dòng 130: 5. Thiết kế thuật toán và Pseudocode
- Dòng 132: 5.1. Thuật toán 1 — Tìm tập biến Nullable (`find_nullable_variables`)
- Dòng 161: 5.2. Thuật toán 2 — Sinh ký hiệu bắt đầu mới (`generate_fresh_start_symbol` / `addFreshStart`)
- Dòng 175: 5.3. Thuật toán 3 — Loại bỏ luật sinh ε (`removeEpsilon`)
- Dòng 232: 6. Chứng minh điều kiện dừng và tính đúng đắn
- Dòng 234: 6.1. Điều kiện dừng
- Dòng 245: 6.2. Tính đúng đắn và bảo toàn ngôn ngữ
- Dòng 253: 7. Phân tích độ phức tạp
- Dòng 269: 8. Ví dụ Input và Output thực tế
- Dòng 273: Input
- Dòng 281: Quá trình thực hiện
- Dòng 293: Output JSON thực tế từ `removeEpsilon(grammar).to_dict()`
- Dòng 337: 9. Cấu trúc mã nguồn liên quan
- Dòng 348: 10. Kiểm thử và kết quả thực tế
- Dòng 350: 10.1. Môi trường kiểm thử
- Dòng 357: 10.2. Lệnh chạy kiểm thử
- Dòng 367: 10.3. Bảng tổng hợp kết quả
- Dòng 384: 10.4. Các trường hợp biên đã kiểm chứng
- Dòng 404: 11. Hạn chế hiện tại và hướng phát triển
- Dòng 406: 11.1. Hạn chế
- Dòng 412: 11.2. Hướng phát triển
- Dòng 420: 12. Nội dung cần nắm khi bảo vệ cá nhân (TV2)
- Dòng 433: 13. Minh chứng
- Dòng 445: 14. Tài liệu tham khảo
- Dòng 453: 15. Khai báo sử dụng AI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 10.

- Dòng 39: ## 3. Cơ sở lý thuyết (R05)
- Dòng 59: Theo Định nghĩa dạng chuẩn Chomsky (CNF) [1], [2], mọi luật sinh chỉ được phép có dạng $A \to BC$ ($B, C \in V$) hoặc $A \to a$ ($a \in \Sigma$). Ngoại lệ duy nhất cho phép là $S_0 \to \varepsilon$ khi và chỉ khi:
- Dòng 77: ### 3.3. Định lý bảo toàn ngôn ngữ
- Dòng 79: Theo Định lý 5.3 [2], [3]: với mọi CFG $G = (V, \Sigma, P, S)$, xây dựng $P'$ bằng cách lấy mọi luật $A \to X_1 X_2 \dots X_m \in P$ ($m \ge 1$), sinh mọi luật $A \to \alpha_1 \alpha_2 \dots \alpha_m$ sao cho:
- Dòng 101: - **Input:** `grammar: Grammar` định nghĩa tại `app/models/grammar.py` với 4 thành phần `variables: set[str]`, `terminals: set[str]`, `productions: dict[str, set[tuple[str, ...]]]`, `start_symbol: str` và hằng số `EPSILON = ()`.
- Dòng 248: - **Bảo toàn mọi chuỗi khác rỗng ($w \in L(G) \setminus \{\varepsilon\} \iff w \in L(G') \setminus \{\varepsilon\}$):** Theo Định lý 5.3 [2], [3], mọi dẫn xuất trong $G$ có sử dụng các biến nullable triệt tiêu thành $\varepsilon$ đều tương ứng trực tiếp với một dẫn xuất trong $G'$ dùng luật biến thể đã bỏ các vị trí nullable đó, và ngược lại.
- Dòng 422: 1. Định nghĩa biến **nullable** ($A \Rightarrow^* \varepsilon$) và phân biệt với luật sinh $\varepsilon$ trực tiếp ($A \to \varepsilon$).
- Dòng 447: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 448: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages — Simplification of CFGs).
- Dòng 456: - **Phần tự kiểm chứng:** Toàn bộ thuật toán `find_nullable_variables`, `addFreshStart`, `removeEpsilon` được đối chiếu trực tiếp với Định lý 5.3 trong giáo trình môn học, chạy kiểm thử tự động trên 52 unit test (102 test toàn dự án đều PASS), bao gồm đối chiếu bảo toàn ngôn ngữ trên các ví dụ giáo trình và slide bài giảng. Thành viên TV2 nắm rõ từng dòng mã và chịu trách nhiệm giải thích khi bảo vệ.

#### Input / Output

Số vị trí có từ khóa: 13.

- Dòng 25: - Đảm bảo tính **bất biến đầu vào** (*immutability* — không sửa trực tiếp đối tượng `Grammar` gốc) và tính **xác định** (*determinism*).
- Dòng 97: ## 4. Mô hình dữ liệu và Input/Output
- Dòng 99: ### 4.1. Input và Output
- Dòng 101: - **Input:** `grammar: Grammar` định nghĩa tại `app/models/grammar.py` với 4 thành phần `variables: set[str]`, `terminals: set[str]`, `productions: dict[str, set[tuple[str, ...]]]`, `start_symbol: str` và hằng số `EPSILON = ()`.
- Dòng 102: - **Output:** Đối tượng `RemoveEpsilonResult`:
- Dòng 106: | `grammar` | `Grammar` | Văn phạm mới sau khi loại bỏ $\varepsilon$-production (độc lập với input) |
- Dòng 269: ## 8. Ví dụ Input và Output thực tế
- Dòng 273: ### Input
- Dòng 293: ### Output JSON thực tế từ `removeEpsilon(grammar).to_dict()`
- Dòng 398: | Đầu vào sai kiểu (`None`, `str`, `int`, `list`) | Ném `TypeError` rõ ràng (PASS) |
- Dòng 399: | Bất biến đầu vào (*Immutability*) | Snapshot `deepcopy` của `Grammar` trước/sau không đổi 100% (PASS) |
- Dòng 416: - Chuẩn hóa lớp trace/diagnostics chung cho toàn bộ pipeline `CFG → CNF` và bộ test bất biến input tổng quát ở **T12**.

#### Thuat toan

Số vị trí có từ khóa: 15.

- Dòng 9: | Nhóm công việc | Thuật toán cốt lõi (`CFG → CNF`) |
- Dòng 22: - Tự cài đặt thuật toán tìm tập biến có thể triệt tiêu (**nullable variables**) bằng lặp điểm cố định (*fixed-point iteration*) đến khi tập không đổi.
- Dòng 23: - Tự cài đặt thuật toán thêm ký hiệu bắt đầu mới (`addFreshStart`) và loại bỏ toàn bộ $\varepsilon$-production (`removeEpsilon`) nhưng bảo toàn chính xác ngôn ngữ $L(G)$, kể cả trường hợp $\varepsilon \in L(G)$.
- Dòng 57: ### 3.2. Vai trò trong pipeline chuyển CFG → CNF (liên kết R10)
- Dòng 64: Trong pipeline chuẩn hóa `CFG → CNF` của dự án, thứ tự thực hiện là:
- Dòng 130: ## 5. Thiết kế thuật toán và Pseudocode
- Dòng 132: ### 5.1. Thuật toán 1 — Tìm tập biến Nullable (`find_nullable_variables`)
- Dòng 161: ### 5.2. Thuật toán 2 — Sinh ký hiệu bắt đầu mới (`generate_fresh_start_symbol` / `addFreshStart`)
- Dòng 175: ### 5.3. Thuật toán 3 — Loại bỏ luật sinh ε (`removeEpsilon`)
- Dòng 241: - Ngay cả khi văn phạm chứa chu trình biến (ví dụ $A \to B, B \to A$ hoặc $A \to B, B \to A \mid \varepsilon$), thuật toán vẫn dừng chắc chắn vì mỗi biến chỉ được thêm vào `nullable` tối đa 1 lần.
- Dòng 410: - **Chưa tích hợp vào endpoint Flask:** Endpoint `/api/normalize` và pipeline hợp nhất sẽ được nối ở các task sau (T12, T21A).
- Dòng 416: - Chuẩn hóa lớp trace/diagnostics chung cho toàn bộ pipeline `CFG → CNF` và bộ test bất biến input tổng quát ở **T12**.

#### Ma nguon

Số vị trí có từ khóa: 14.

- Dòng 22: - Tự cài đặt thuật toán tìm tập biến có thể triệt tiêu (**nullable variables**) bằng lặp điểm cố định (*fixed-point iteration*) đến khi tập không đổi.
- Dòng 23: - Tự cài đặt thuật toán thêm ký hiệu bắt đầu mới (`addFreshStart`) và loại bỏ toàn bộ $\varepsilon$-production (`removeEpsilon`) nhưng bảo toàn chính xác ngôn ngữ $L(G)$, kể cả trường hợp $\varepsilon \in L(G)$.
- Dòng 101: - **Input:** `grammar: Grammar` định nghĩa tại `app/models/grammar.py` với 4 thành phần `variables: set[str]`, `terminals: set[str]`, `productions: dict[str, set[tuple[str, ...]]]`, `start_symbol: str` và hằng số `EPSILON = ()`.
- Dòng 130: ## 5. Thiết kế thuật toán và Pseudocode
- Dòng 159: > **Ghi chú cài đặt:** Việc gom `newly_nullable` theo từng lượt đồng bộ (cập nhật `nullable` sau khi duyệt hết toàn bộ biến trong lượt) đảm bảo `nullable_iterations` luôn xác định (*deterministic*), không phụ thuộc thứ tự hash của `dict`/`set` trong Python.
- Dòng 173: Tên sinh ra (`S0`, `S1`, `S2`, ...) luôn khớp tuyệt đối với quy ước biểu thức chính quy biến `[A-Z][0-9]*'*` trong `app/services/tokenizer.py`.
- Dòng 337: ## 9. Cấu trúc mã nguồn liên quan
- Dòng 341: | `app/algorithms/cnf/remove_epsilon.py` | Tạo mới | Cài đặt `find_nullable_variables`, `generate_fresh_start_symbol`, `addFreshStart`, `removeEpsilon` và các dataclass log |
- Dòng 342: | `app/algorithms/cnf/__init__.py` | Cập nhật | Re-export API công khai của module loại bỏ $\varepsilon$ |
- Dòng 343: | `tests/test_remove_epsilon.py` | Tạo mới | Bộ 52 unit test tự động cho T04 |
- Dòng 377: | **Tổng riêng T04 (`tests/test_remove_epsilon.py`)** | **52** | **52** | **0** |
- Dòng 378: | T01 Flask skeleton (`tests/test_app.py`) | 4 | 4 | 0 |

#### Kiem thu

Số vị trí có từ khóa: 12.

- Dòng 26: - Kiểm thử tự động đầy đủ bằng Pytest cho các trường hợp chuẩn, trường hợp phức tạp và trường hợp biên.
- Dòng 108: | `log` | `EpsilonStepLog` | Nhật ký chi tiết phục vụ hiển thị, chẩn đoán (T12) và kiểm thử |
- Dòng 348: ## 10. Kiểm thử và kết quả thực tế
- Dòng 350: ### 10.1. Môi trường kiểm thử
- Dòng 354: - Pytest: `9.2.0`
- Dòng 357: ### 10.2. Lệnh chạy kiểm thử
- Dòng 369: | Nhóm kiểm thử | Số test | PASS | FAIL |
- Dòng 414: - Mở rộng ma trận kiểm thử tích hợp Parser + `removeEpsilon` trong **T05**.
- Dòng 436: - [x] Ảnh chụp kết quả chạy riêng T04 (`pytest tests/test_remove_epsilon.py -v` - **52 passed**):
- Dòng 438: ![T04 task tests passed](../contributions/TV2/evidence/T04/t04-task-tests-passed.png)
- Dòng 440: - [ ] Ảnh chụp kết quả chạy toàn dự án (`pytest -v`): `evidence/T04/t04-all-tests-passed.png`.
- Dòng 456: - **Phần tự kiểm chứng:** Toàn bộ thuật toán `find_nullable_variables`, `addFreshStart`, `removeEpsilon` được đối chiếu trực tiếp với Định lý 5.3 trong giáo trình môn học, chạy kiểm thử tự động trên 52 unit test (102 test toàn dự án đều PASS), bao gồm đối chiếu bảo toàn ngôn ngữ trên các ví dụ giáo trình và slide bài giảng. Thành viên TV2 nắm rõ từng dòng mã và chịu trách nhiệm giải thích khi bảo vệ.

#### Edge case

Số vị trí có từ khóa: 10.

- Dòng 26: - Kiểm thử tự động đầy đủ bằng Pytest cho các trường hợp chuẩn, trường hợp phức tạp và trường hợp biên.
- Dòng 30: - **Trong phạm vi T04:** Tìm tập biến nullable, tạo ký hiệu bắt đầu mới `S0` không trùng tên khi cần, sinh mọi biến thể luật sinh hợp lệ khi loại bỏ biến nullable, loại bỏ luật trùng, xóa mọi luật sinh $\varepsilon$ không thuộc ngoại lệ `S0 -> ε`, ghi log và cảnh báo.
- Dòng 59: Theo Định nghĩa dạng chuẩn Chomsky (CNF) [1], [2], mọi luật sinh chỉ được phép có dạng $A \to BC$ ($B, C \in V$) hoặc $A \to a$ ($a \in \Sigma$). Ngoại lệ duy nhất cho phép là $S_0 \to \varepsilon$ khi và chỉ khi:
- Dòng 247: - **Không còn $\varepsilon$-production sai quy tắc:** Mọi luật $A \to \varepsilon$ vi phạm đều bị loại bỏ và mọi biến thể `variant == EPSILON` đều bị lọc bỏ. Ngoại lệ duy nhất có thể tồn tại là $S_{\text{new}} \to \varepsilon$ khi $S \in N$; khi đó hoặc $S$ vốn không xuất hiện ở vế phải (giữ $S_{\text{new}} = S$), hoặc $S$ có ở vế phải nên đã tách sang biến mới $S_{\text{new}} = S_0$ không xuất hiện ở bất kỳ vế phải nào.
- Dòng 375: | Trường hợp biên, bất biến, determinism & log | 12 | 12 | 0 |
- Dòng 384: ### 10.4. Các trường hợp biên đã kiểm chứng
- Dòng 386: | Trường hợp biên | Hành vi mong đợi & kết quả thực tế |
- Dòng 404: ## 11. Hạn chế hiện tại và hướng phát triển
- Dòng 406: ### 11.1. Hạn chế
- Dòng 455: - **Công cụ sử dụng:** Trợ lý AI hỗ trợ lập trình trong quá trình thiết kế cấu trúc log, rà soát các trường hợp biên, gợi ý kịch bản unit test và hoàn thiện bố cục tài liệu Markdown.

#### Do phuc tap

Số vị trí có từ khóa: 3.

- Dòng 253: ## 7. Phân tích độ phức tạp
- Dòng 257: | Thành phần | Độ phức tạp thời gian | Độ phức tạp bộ nhớ | Giải thích |
- Dòng 428: 7. Độ phức tạp thời gian/bộ nhớ, đặc biệt trường hợp xấu nhất $O(|P| \cdot m \cdot 2^k)$.

#### Trich dan

Số vị trí có từ khóa: 10.

- Dòng 88: Để bảo toàn trọn vẹn $L(G)$ kể cả khi $\varepsilon \in L(G)$ và đồng thời giữ kết quả gọn nhất theo chuẩn **Hopcroft** [2], ta kiểm tra:
- Dòng 93: Khi đó $L(G') = L(G)$ trong mọi trường hợp và hoàn toàn khớp chuẩn kiểm chứng CNF của Hopcroft [2].
- Dòng 287: 2. **Kiểm tra điều kiện sinh `S0` (chuẩn Hopcroft):** `S ∈ nullable` nhưng `S` **không** xuất hiện ở vế phải luật nào $\implies$ không cần tạo `S0`, giữ nguyên ký hiệu bắt đầu `S` và bổ sung trực tiếp `S -> ε`.
- Dòng 392: | `S` không sinh $\varepsilon$ nhưng xuất hiện ở vế phải (`S -> aS \| a`) | Giữ nguyên `S`, **không** tạo `S0` theo chuẩn Hopcroft (PASS) |
- Dòng 425: 4. Vì sao theo chuẩn Hopcroft chỉ cần tạo ký hiệu bắt đầu mới `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, còn khi $S$ không xuất hiện ở vế phải thì có thể giữ trực tiếp $S \to \varepsilon$ mà vẫn hợp lệ CNF.
- Dòng 445: ## 14. Tài liệu tham khảo
- Dòng 447: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 448: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages — Simplification of CFGs).
- Dòng 449: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
- Dòng 456: - **Phần tự kiểm chứng:** Toàn bộ thuật toán `find_nullable_variables`, `addFreshStart`, `removeEpsilon` được đối chiếu trực tiếp với Định lý 5.3 trong giáo trình môn học, chạy kiểm thử tự động trên 52 unit test (102 test toàn dự án đều PASS), bao gồm đối chiếu bảo toàn ngôn ngữ trên các ví dụ giáo trình và slide bài giảng. Thành viên TV2 nắm rõ từng dòng mã và chịu trách nhiệm giải thích khi bảo vệ.

### Nguồn tham khảo được nhắc đến

- Dòng 88: Để bảo toàn trọn vẹn $L(G)$ kể cả khi $\varepsilon \in L(G)$ và đồng thời giữ kết quả gọn nhất theo chuẩn **Hopcroft** [2], ta kiểm tra:
- Dòng 93: Khi đó $L(G') = L(G)$ trong mọi trường hợp và hoàn toàn khớp chuẩn kiểm chứng CNF của Hopcroft [2].
- Dòng 287: 2. **Kiểm tra điều kiện sinh `S0` (chuẩn Hopcroft):** `S ∈ nullable` nhưng `S` **không** xuất hiện ở vế phải luật nào $\implies$ không cần tạo `S0`, giữ nguyên ký hiệu bắt đầu `S` và bổ sung trực tiếp `S -> ε`.
- Dòng 392: | `S` không sinh $\varepsilon$ nhưng xuất hiện ở vế phải (`S -> aS \| a`) | Giữ nguyên `S`, **không** tạo `S0` theo chuẩn Hopcroft (PASS) |
- Dòng 425: 4. Vì sao theo chuẩn Hopcroft chỉ cần tạo ký hiệu bắt đầu mới `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, còn khi $S$ không xuất hiện ở vế phải thì có thể giữ trực tiếp $S \to \varepsilon$ mà vẫn hợp lệ CNF.
- Dòng 447: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 448: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages — Simplification of CFGs).
- Dòng 449: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
- Dòng 456: - **Phần tự kiểm chứng:** Toàn bộ thuật toán `find_nullable_variables`, `addFreshStart`, `removeEpsilon` được đối chiếu trực tiếp với Định lý 5.3 trong giáo trình môn học, chạy kiểm thử tự động trên 52 unit test (102 test toàn dự án đều PASS), bao gồm đối chiếu bảo toàn ngôn ngữ trên các ví dụ giáo trình và slide bài giảng. Thành viên TV2 nắm rõ từng dòng mã và chịu trách nhiệm giải thích khi bảo vệ.

### URL được ghi nhận

- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/5

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cnf/__init__.py`
- `app/algorithms/cnf/remove_epsilon.py`
- `app/models/grammar.py`
- `app/services/tokenizer.py`
- `tests/test_app.py`
- `tests/test_parser.py`
- `tests/test_remove_epsilon.py`

## TV2 - T05-test-parser-epsilon

Nguồn: [T05-test-parser-epsilon.md](../contributions/TV2/T05-test-parser-epsilon.md).

Số dòng: 236.

### Danh sách đề mục

- Dòng 1: T05 — Kiểm thử Parser CFG và Loại bỏ ε-production (`test_parser_epsilon.py`)
- Dòng 3: 1. Thông tin task
- Dòng 18: 2. Mục tiêu và phạm vi
- Dòng 20: 2.1. Mục tiêu
- Dòng 31: 2.2. Phạm vi
- Dòng 38: 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)
- Dòng 56: 4. Ma trận kiểm thử chi tiết (Expected / Actual / Pass–Fail)
- Dòng 60: 4.1. Nhóm A — Parser CFG: Hợp lệ & Biên hợp lệ (`TestParserValidMatrix` — 10 test)
- Dòng 75: 4.2. Nhóm B — Parser CFG: Không hợp lệ & Lỗi theo dòng (`TestParserInvalidMatrix` — 42 test)
- Dòng 95: 4.3. Nhóm C — `removeEpsilon`: Ma trận trực tiếp / gián tiếp / biên (`TestRemoveEpsilonMatrix` — 13 test)
- Dòng 113: 4.4. Nhóm D — Tích hợp đầu–cuối `parseGrammar → removeEpsilon` (`TestParserEpsilonIntegrationMatrix` — 15 test)
- Dòng 128: 5. Cách chạy kiểm thử bằng một lệnh & Kết quả thực tế
- Dòng 130: 5.1. Môi trường thực thi
- Dòng 136: 5.2. Lệnh chạy kiểm thử
- Dòng 146: 5.3. Bảng tổng hợp kết quả thực tế
- Dòng 167: 6. Phân tích lỗi phát hiện, hành vi biên và hạn chế hiện tại
- Dòng 171: 6.1. Lỗi phát hiện và xử lý trong quá trình viết test T05
- Dòng 174: 6.2. Phân tích 6 hạn chế & hành vi biên của hệ thống hiện tại
- Dòng 187: 7. Liên kết chuẩn bị cho mục báo cáo R19 và Test Runner tổng (T22)
- Dòng 196: 8. Nội dung chuẩn bị bảo vệ cá nhân (TV2)
- Dòng 205: 9. Minh chứng
- Dòng 223: 10. Tài liệu tham khảo
- Dòng 233: 11. Khai báo sử dụng AI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 5.

- Dòng 42: 1. **Đối chiếu trực tiếp đặc tả & Định lý lý thuyết:**
- Dòng 44: - `removeEpsilon`: đối chiếu Định lý 5.3 [1], [2], [3] (tập biến nullable, tổ hợp $2^k - 1$, điều kiện tạo `S0` và bảo toàn $\varepsilon$).
- Dòng 199: 2. Cách xác định kết quả đúng (*Test Oracle*) mà không phụ thuộc cảm tính: đối chiếu Định lý 5.3, kiểm tra 2 hậu điều kiện bất biến (`_assert_epsilon_invariants`), kiểm chứng bảo toàn ngôn ngữ bằng BFS (`_derive_bounded_language`) và kiểm chứng *round-trip* qua `parseGrammar`.
- Dòng 225: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 226: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).

#### Input / Output

Số vị trí có từ khóa: 14.

- Dòng 14: | Đầu ra | `tests/test_parser_epsilon.py`, bảng ma trận kiểm thử, báo cáo phân tích lỗi/hạn chế và file `.md` |
- Dòng 27: - Kiểm chứng luồng tích hợp đầu–cuối `parseGrammar → removeEpsilon` (tương đương định dạng nhập, round-trip serialize quay lại parser, bất biến đầu vào, tính xác định và bảo toàn ngôn ngữ $L(G') = L(G)$).
- Dòng 50: - Serialize `result.grammar` về lại văn bản CFG rồi gọi `parseGrammar` để chứng minh đầu ra của T04 tương thích 100% với cú pháp của T02/T03.
- Dòng 52: - Chạy lặp 5 lần để khẳng định đầu ra JSON hoàn toàn xác định (*deterministic*).
- Dòng 62: | Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
- Dòng 77: | Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
- Dòng 79: | `TC-PI01` | Không hợp lệ / Biên | Input rỗng / chỉ khoảng trắng (`""`, `"   "`, `"\t\r\n"`, `"\n\n"`) | `success=False`, `grammar=None`, `EMPTY_INPUT` ở dòng 1 | 4/4 biến thể đúng | **PASS** |
- Dòng 80: | `TC-PI02` | Không hợp lệ / Biên | Input sai kiểu (`None`, `123`, `["S -> a"]`, `{"S": "a"}`) | `INVALID_INPUT_TYPE`, không crash | 4/4 biến thể đúng | **PASS** |
- Dòng 97: | Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
- Dòng 115: | Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
- Dòng 117: | `TC-IN01` | Tích hợp | ASCII chuẩn vs Unicode (`→`, `｜`, `\u00a0`, CRLF, dòng rỗng, luật trùng) qua toàn luồng | Output JSON `removeEpsilon(...).to_dict()` trùng khớp 100% | Khớp tuyệt đối | **PASS** |
- Dòng 119: | `TC-IN03` | Tích hợp / Biên | **Round-trip:** serialize output `removeEpsilon` (4 grammar gồm `S0`, `S2`, `id`, `num`, `ε`) rồi gọi lại `parseGrammar` | Parse thành công cả 4/4 và `to_dict()` giống hệt bản gốc | 4/4 ca PASS | **PASS** |

#### Thuat toan

Số vị trí có từ khóa: 3.

- Dòng 34: - **Ngoài phạm vi T05:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (các module T02/T03/T04 trên `develop` giữ nguyên ổn định); các bước loại unit (T06), loại useless (T07), thay terminal/binarization (T08) và tích hợp test CNF toàn pipeline (T15) sẽ được kết hợp khi tổng hợp mục báo cáo **R19**.
- Dòng 183: | 6 | `remove_epsilon.py` | **Chưa dọn biến hết luật sinh và unit self-loop trong cùng bước:** `S -> ε` để lại `S` rỗng luật sinh (có warning); `A -> SA` tạo self-loop `A -> A`. | `TC-RE11`, `TC-IN08` | Đúng theo ranh giới thiết kế pipeline; bắt buộc phải chạy nối tiếp `removeUnit` (T06) và `removeUseless` (T07) trước khi đưa vào `validateCNF` (T09) và CYK. |
- Dòng 191: - Khi TV1 hoàn thành **T15** (`test_cnf` bao phủ `removeUnit`, `removeUseless`, thay terminal, binarization, `validateCNF` và *idempotence* toàn pipeline), TV2 sẽ ghép trực tiếp vào bảng tổng hợp của R19.

#### Ma nguon

Số vị trí có từ khóa: 28.

- Dòng 1: # T05 — Kiểm thử Parser CFG và Loại bỏ ε-production (`test_parser_epsilon.py`)
- Dòng 14: | Đầu ra | `tests/test_parser_epsilon.py`, bảng ma trận kiểm thử, báo cáo phân tích lỗi/hạn chế và file `.md` |
- Dòng 26: - Terminal nhiều ký tự `id`/`num`, lỗi parser theo dòng/cột gốc, đủ 11 mã lỗi `ErrorCode`, luật trùng, dòng rỗng và ký hiệu lạ.
- Dòng 33: - **Trong phạm vi T05:** Thiết kế ma trận kiểm thử, cài đặt file `tests/test_parser_epsilon.py`, chạy kiểm thử hồi quy toàn dự án và lập báo cáo phân tích lỗi/hạn chế.
- Dòng 34: - **Ngoài phạm vi T05:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (các module T02/T03/T04 trên `develop` giữ nguyên ổn định); các bước loại unit (T06), loại useless (T07), thay terminal/binarization (T08) và tích hợp test CNF toàn pipeline (T15) sẽ được kết hợp khi tổng hợp mục báo cáo **R19**.
- Dòng 43: - Parser: đối chiếu quy ước token trong `app/services/tokenizer.py` (`VARIABLE: [A-Z][0-9]*'*`, `TERMINAL: id|num|[a-z0-9]`, `ARROW`, `PIPE`, `EPSILON`), quy ước chuẩn hóa `normalizer.py` và 11 mã lỗi `ErrorCode` trong `diagnostics.py`.
- Dòng 58: Toàn bộ ma trận gồm **46 hạng mục Test Case (`TC-PV01..10`, `TC-PI01..15`, `TC-RE01..13`, `TC-IN01..08`)**, khi triển khai với `@pytest.mark.parametrize` tạo thành **80 ca kiểm thử tự động** trong `tests/test_parser_epsilon.py`.
- Dòng 69: | `TC-PV06` | Hợp lệ | Chuẩn hóa `→`, `｜`, `\t`, NBSP (`\u00a0`) so với ASCII chuẩn | `to_dict()` bằng nhau giữa bản Unicode và bản ASCII | Trùng khớp 100% | **PASS** |
- Dòng 82: | `TC-PI04` | Không hợp lệ / Biên | Thừa mũi tên có Unicode & space: `"  S  →  A  →  a"` | `MULTIPLE_ARROWS`, `line=1`, `column=12` (cột gốc) | Đúng cột gốc `12` | **PASS** |
- Dòng 93: | `TC-PI15` | Không hợp lệ | Phủ đủ cả 11 giá trị `ErrorCode` & kiểm tra JSON serialization | Kích hoạt đủ `11/11` `ErrorCode`, `json.dumps` hợp lệ | 11/11 mã lỗi PASS | **PASS** |
- Dòng 117: | `TC-IN01` | Tích hợp | ASCII chuẩn vs Unicode (`→`, `｜`, `\u00a0`, CRLF, dòng rỗng, luật trùng) qua toàn luồng | Output JSON `removeEpsilon(...).to_dict()` trùng khớp 100% | Khớp tuyệt đối | **PASS** |
- Dòng 144: *(Hoặc khi dùng môi trường ảo `.venv` trên Windows: `.venv\Scripts\python.exe -m pytest -v`; chạy riêng T05: `.venv\Scripts\python.exe -m pytest tests/test_parser_epsilon.py -v`.)*

#### Kiem thu

Số vị trí có từ khóa: 32.

- Dòng 1: # T05 — Kiểm thử Parser CFG và Loại bỏ ε-production (`test_parser_epsilon.py`)
- Dòng 9: | Nhóm công việc | Kiểm thử (`Kiểm thử & đánh giá`) |
- Dòng 14: | Đầu ra | `tests/test_parser_epsilon.py`, bảng ma trận kiểm thử, báo cáo phân tích lỗi/hạn chế và file `.md` |
- Dòng 22: - Lập **ma trận kiểm thử đầy đủ** cho Parser CFG (T02/T03) và bước loại bỏ $\varepsilon$-production (T04) theo 3 nhóm bắt buộc của rubric: **Hợp lệ**, **Không hợp lệ** và **Biên**.
- Dòng 28: - Đảm bảo **toàn bộ bộ test dự án chạy được bằng một lệnh duy nhất** (`python -m pytest -v`).
- Dòng 33: - **Trong phạm vi T05:** Thiết kế ma trận kiểm thử, cài đặt file `tests/test_parser_epsilon.py`, chạy kiểm thử hồi quy toàn dự án và lập báo cáo phân tích lỗi/hạn chế.
- Dòng 38: ## 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)
- Dòng 56: ## 4. Ma trận kiểm thử chi tiết (Expected / Actual / Pass–Fail)
- Dòng 58: Toàn bộ ma trận gồm **46 hạng mục Test Case (`TC-PV01..10`, `TC-PI01..15`, `TC-RE01..13`, `TC-IN01..08`)**, khi triển khai với `@pytest.mark.parametrize` tạo thành **80 ca kiểm thử tự động** trong `tests/test_parser_epsilon.py`.
- Dòng 128: ## 5. Cách chạy kiểm thử bằng một lệnh & Kết quả thực tế
- Dòng 134: - Pytest: `9.2.0`
- Dòng 136: ### 5.2. Lệnh chạy kiểm thử

#### Edge case

Số vị trí có từ khóa: 9.

- Dòng 14: | Đầu ra | `tests/test_parser_epsilon.py`, bảng ma trận kiểm thử, báo cáo phân tích lỗi/hạn chế và file `.md` |
- Dòng 29: - Ghi nhận rõ `Expected / Actual / Pass-Fail` và **phân tích sâu các lỗi tiềm ẩn, hành vi biên và hạn chế hiện tại** để phục vụ đánh giá và bảo vệ.
- Dòng 33: - **Trong phạm vi T05:** Thiết kế ma trận kiểm thử, cài đặt file `tests/test_parser_epsilon.py`, chạy kiểm thử hồi quy toàn dự án và lập báo cáo phân tích lỗi/hạn chế.
- Dòng 66: | `TC-PV03` | Biên | Tách tham lam `S -> idnum \| mid \| AidB` vs cách `S -> i d \| n u m` | Tham lam tách `("id","num")`, `("m","id")`, `("A","id","B")`; có cách tách từng ký tự đơn | Khớp hoàn toàn (ghi nhận hạn chế ở Mục 6) | **PASS** |
- Dòng 167: ## 6. Phân tích lỗi phát hiện, hành vi biên và hạn chế hiện tại
- Dòng 169: Quá trình kiểm thử chéo Parser (T02/T03) và `removeEpsilon` (T04) ghi nhận **1 lỗi tự viết test đã sửa ngay** và **6 hạn chế/hành vi biên quan trọng** của hệ thống hiện tại:
- Dòng 174: ### 6.2. Phân tích 6 hạn chế & hành vi biên của hệ thống hiện tại
- Dòng 176: | STT | Module | Hạn chế / Hành vi phát hiện | Minh chứng TC | Tác động & hướng xử lý |
- Dòng 200: 3. Giải thích cụ thể các edge case tiêu biểu đã test: tách tham lam `id`/`num` vs `i d`, lỗi thứ cấp `UNDEFINED_VARIABLE` khi dòng khai báo hỏng, tránh trùng tên `S0`/`S1` thành `S2`, tạo `S0 -> S` không giữ `ε` khi `S` ở RHS nhưng không nullable, và chuỗi 4 biến nullable sinh $2^4 - 1 = 15$ luật.

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 7.

- Dòng 25: - Bảo toàn $S \to \varepsilon$ khi $\varepsilon \in L(G)$ và chỉ tạo ký hiệu bắt đầu mới `S0` (tự tăng `S1`, `S2`... khi trùng tên) theo chuẩn Hopcroft khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải.
- Dòng 107: | `TC-RE09` | Biên | `S` ở RHS nhưng `S ∉ nullable` (`S -> id S \| num`) | Giữ nguyên `S`, không tạo `S0` theo chuẩn Hopcroft (`preserves_epsilon=False`) | Khớp hoàn toàn | **PASS** |
- Dòng 190: - T05 đã chốt xong nửa đầu của R19 gồm: ma trận test hợp lệ/sai cú pháp cho Parser, terminal nhiều ký tự `id`/`num`, `ε` trực tiếp/gián tiếp, bảo toàn `S → ε`, tạo `S0` theo chuẩn Hopcroft khi `S` sinh `ε` và xuất hiện ở vế phải, round-trip và bảo toàn ngôn ngữ.
- Dòng 223: ## 10. Tài liệu tham khảo
- Dòng 225: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 226: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
- Dòng 227: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).

### Nguồn tham khảo được nhắc đến

- Dòng 25: - Bảo toàn $S \to \varepsilon$ khi $\varepsilon \in L(G)$ và chỉ tạo ký hiệu bắt đầu mới `S0` (tự tăng `S1`, `S2`... khi trùng tên) theo chuẩn Hopcroft khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải.
- Dòng 107: | `TC-RE09` | Biên | `S` ở RHS nhưng `S ∉ nullable` (`S -> id S \| num`) | Giữ nguyên `S`, không tạo `S0` theo chuẩn Hopcroft (`preserves_epsilon=False`) | Khớp hoàn toàn | **PASS** |
- Dòng 190: - T05 đã chốt xong nửa đầu của R19 gồm: ma trận test hợp lệ/sai cú pháp cho Parser, terminal nhiều ký tự `id`/`num`, `ε` trực tiếp/gián tiếp, bảo toàn `S → ε`, tạo `S0` theo chuẩn Hopcroft khi `S` sinh `ε` và xuất hiện ở vế phải, round-trip và bảo toàn ngôn ngữ.
- Dòng 225: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
- Dòng 226: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
- Dòng 227: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
- Dòng 228: 4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. Truy cập tại https://docs.pytest.org/ (ngày truy cập: 26/11/2026).

### URL được ghi nhận

- https://docs.pytest.org/
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/8

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/services/tokenizer.py`
- `diagnostics.py`
- `normalizer.py`
- `parser.py`
- `remove_epsilon.py`
- `test_*.py`
- `test_parser_epsilon.py`
- `tests/test_app.py`
- `tests/test_parser.py`
- `tests/test_parser_epsilon.py`
- `tests/test_parser_errors.py`
- `tests/test_remove_epsilon.py`
- `tokenizer.py`

## TV2 - T09-cnf-validator

Nguồn: [T09-cnf-validator.md](../contributions/TV2/T09-cnf-validator.md).

Số dòng: 353.

### Danh sách đề mục

- Dòng 1: T09 - CNF Validator và Diagnostics (`validateCNF`)
- Dòng 3: 1. Thông tin task
- Dòng 18: 2. Mục tiêu và phạm vi
- Dòng 20: 2.1. Mục tiêu
- Dòng 26: 2.2. Phạm vi
- Dòng 33: 3. Cơ sở lý thuyết và Bảng điều kiện CNF
- Dòng 43: Quy ước thiết kế cho 2 trường hợp biên
- Dòng 54: 4. Bảng mã vi phạm (`CNFViolationCode`)
- Dòng 74: 5. Thiết kế giải thuật và Độ phức tạp
- Dòng 76: 5.1. Cấu trúc dữ liệu trả về
- Dòng 89: 5.2. Pseudocode
- Dòng 153: 5.3. Độ phức tạp
- Dòng 163: 6. Ví dụ Input / Output JSON thực tế
- Dòng 249: 7. Kiểm thử và kết quả thực tế
- Dòng 251: 7.1. Môi trường thực thi
- Dòng 257: 7.2. Lệnh chạy
- Dòng 267: 7.3. Bảng tổng hợp kết quả toàn dự án
- Dòng 287: 7.4. Ma trận kiểm thử T09 (`tests/test_validate_cnf.py` - 53 test)
- Dòng 299: 8. Hạn chế và lưu ý tích hợp
- Dòng 314: 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)
- Dòng 325: 10. Minh chứng
- Dòng 340: 11. Tài liệu tham khảo
- Dòng 350: 12. Khai báo sử dụng AI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 3.

- Dòng 33: ## 3. Cơ sở lý thuyết và Bảng điều kiện CNF
- Dòng 342: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 343: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages - Chomsky Normal Form).

#### Input / Output

Số vị trí có từ khóa: 8.

- Dòng 14: | Đầu ra bàn giao | `app/algorithms/cnf/validate_cnf.py`, re-export `__init__.py`, `tests/test_validate_cnf.py`, bảng điều kiện CNF và file `.md` |
- Dòng 24: - Đảm bảo không sửa đổi `Grammar` đầu vào, kết quả chạy lặp luôn giống nhau (deterministic) và chuyển đổi trực tiếp sang JSON (`to_dict()`).
- Dòng 157: - **Sắp xếp để kết quả xác định (`sorted`):** **$O(|P| \log |P|)$** (nhờ vậy output JSON luôn giống nhau giữa các lần chạy).
- Dòng 163: ## 6. Ví dụ Input / Output JSON thực tế
- Dòng 165: Với văn phạm đầu vào:
- Dòng 173: Output thực tế của `validateCNF(grammar).to_dict()`:
- Dòng 285: *(Lỗi nhỏ phát hiện trong lần chạy đầu: `test_deterministic_output` dùng biến `C` ở vế phải nhưng quên khai báo dòng `C -> c`, khiến `parseGrammar` báo `UNDEFINED_VARIABLE`. Sau khi thêm `C -> c`, cả 46/46 test T09 và 399/399 test toàn dự án đều PASS.)*
- Dòng 294: | `TestValidateCNFContract` | 9 | Input sai kiểu (`None`, `str`, `int`, `dict`, `list`); bất biến `deepcopy`; chạy lặp 3 lần determinism; `json.dumps` (gồm `rhs=None`); alias `validateCNF is validate_cnf` | `TypeError` với input sai; không mutate; JSON hợp lệ | 9/9 khớp | **PASS** |

#### Thuat toan

Số vị trí có từ khóa: 11.

- Dòng 9: | Nhóm công việc | Thuật toán cốt lõi (CFG -> CNF) |
- Dòng 13: | Mục báo cáo liên quan | **R09** (TV2 viết chính), góp phần vào **R10** (tổng hợp pipeline CFG -> CNF) |
- Dòng 22: - Xây dựng bộ kiểm chứng tự động `validateCNF(grammar)` xác nhận một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ có đạt **Dạng chuẩn Chomsky (CNF)** hay không trước khi đưa vào bước lập chỉ mục luật (T11) và thuật toán CYK (T13/T14).
- Dòng 23: - Kiểm tra chi tiết **từng luật sinh** và báo lỗi theo cấu trúc rõ ràng: mã vi phạm (`code`), luật vi phạm (`rule`), lý do (`message`), gợi ý khắc phục (`suggestion`) và bước pipeline cần chạy (`fix_step`).
- Dòng 28: - **Trong phạm vi T09:** Cài đặt `app/algorithms/cnf/validate_cnf.py`, export trong `app/algorithms/cnf/__init__.py`, viết 53 test case trong `tests/test_validate_cnf.py` (kèm test tích hợp pipeline T04 -> T08) và tài liệu `T09-cnf-validator.md`. *(Bản gốc PR #14 gồm 46 test; bổ sung thêm 7 test ở `fix/T09-validator-strict` theo review của nhóm trưởng.)*
- Dòng 29: - **Ngoài phạm vi T09:** Không sửa mã nguồn thuật toán của các task khác (T02–T08); không dựng chỉ mục CNF (T11) và chưa ghép bộ log tổng hợp toàn pipeline (T12).
- Dòng 47: - Khác biệt với chuẩn Sipser chặt [1] (cấm $S$ ở vế phải trong mọi trường hợp): pipeline của nhóm áp dụng thống nhất chuẩn **Hopcroft** ở cả `removeEpsilon` (T04) lẫn `validateCNF` (T09) — chỉ sinh `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, nên vừa giữ văn phạm CNF gọn nhất vừa đảm bảo $\varepsilon \in L(G)$ an toàn cho CYK.
- Dòng 74: ## 5. Thiết kế giải thuật và Độ phức tạp
- Dòng 89: ### 5.2. Pseudocode
- Dòng 295: | `TestCNFPipelineValidation` | 9 | 7 grammar chạy trọn pipeline T04->T08 rồi `validateCNF`; kiểm tra **từng bước** lỗi biến mất đúng thứ tự trên `S->ASA\|aB, A->B\|S, B->b\|ε`; chu trình ngôn ngữ rỗng `S->A->B->A` | Sau mỗi bước hết đúng mã lỗi tương ứng; cuối pipeline `is_cnf=True` | 9/9 khớp | **PASS** |
- Dòng 352: - **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát tích hợp pipeline T01–T08, đề xuất danh mục mã lỗi `CNFViolationCode`, viết khung code `validate_cnf.py`, bộ test `test_validate_cnf.py` và biên tập tài liệu Markdown.

#### Ma nguon

Số vị trí có từ khóa: 28.

- Dòng 10: | Hàm / lớp chính | `validate_cnf` (`validateCNF`), `CNFViolationCode`, `CNFViolation`, `CNFRuleCheck`, `ValidateCNFResult` |
- Dòng 14: | Đầu ra bàn giao | `app/algorithms/cnf/validate_cnf.py`, re-export `__init__.py`, `tests/test_validate_cnf.py`, bảng điều kiện CNF và file `.md` |
- Dòng 23: - Kiểm tra chi tiết **từng luật sinh** và báo lỗi theo cấu trúc rõ ràng: mã vi phạm (`code`), luật vi phạm (`rule`), lý do (`message`), gợi ý khắc phục (`suggestion`) và bước pipeline cần chạy (`fix_step`).
- Dòng 28: - **Trong phạm vi T09:** Cài đặt `app/algorithms/cnf/validate_cnf.py`, export trong `app/algorithms/cnf/__init__.py`, viết 53 test case trong `tests/test_validate_cnf.py` (kèm test tích hợp pipeline T04 -> T08) và tài liệu `T09-cnf-validator.md`. *(Bản gốc PR #14 gồm 46 test; bổ sung thêm 7 test ở `fix/T09-validator-strict` theo review của nhóm trưởng.)*
- Dòng 29: - **Ngoài phạm vi T09:** Không sửa mã nguồn thuật toán của các task khác (T02–T08); không dựng chỉ mục CNF (T11) và chưa ghép bộ log tổng hợp toàn pipeline (T12).
- Dòng 54: ## 4. Bảng mã vi phạm (`CNFViolationCode`)
- Dòng 78: Cài đặt tại [validate_cnf.py](../../app/algorithms/cnf/validate_cnf.py), re-export qua [`__init__.py`](../../app/algorithms/cnf/__init__.py):
- Dòng 80: - `CNFViolationCode(StrEnum)`: 9 mã vi phạm dạng chuỗi, tương thích Python 3.11+.
- Dòng 81: - `CNFViolation`: `code`, `lhs`, `rhs` (`Production | None`), `message`, `suggestion`, `fix_step`, `to_dict()`.
- Dòng 82: - `CNFRuleCheck`: `lhs`, `rhs`, `form`, `codes`, property `is_valid`, `to_dict()`.
- Dòng 89: ### 5.2. Pseudocode
- Dòng 271: | `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |

#### Kiem thu

Số vị trí có từ khóa: 12.

- Dòng 249: ## 7. Kiểm thử và kết quả thực tế
- Dòng 255: - Pytest: `9.2.0`
- Dòng 269: | File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
- Dòng 281: | **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T09 + PR #15** | **442** | **442** | **0** | **0.71s** |
- Dòng 287: ### 7.4. Ma trận kiểm thử T09 (`tests/test_validate_cnf.py` - 53 test)
- Dòng 289: | Nhóm kiểm thử | Số test | Kịch bản chính | Expected | Actual | Trạng thái |
- Dòng 327: - [x] Ảnh chụp terminal chạy riêng bộ test T09 (`pytest tests/test_validate_cnf.py -v` - **46 passed**):
- Dòng 329: ![T09 task tests passed](../contributions/TV2/evidence/T09/t09-task-tests-passed.png)
- Dòng 331: - [x] Ảnh chụp terminal chạy toàn dự án (`pytest -v` - **399 passed**):
- Dòng 333: ![T09 all tests passed](../contributions/TV2/evidence/T09/t09-all-tests-passed.png)
- Dòng 345: 4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 08/12/2026).
- Dòng 353: - **Phần tự kiểm chứng:** Đã trực tiếp kiểm tra các quy ước thiết kế (chuẩn Hopcroft, xử lý văn phạm rỗng, $V \cap \Sigma = \emptyset$), chạy `pytest` xác nhận **53/53 test T09** và **442/442 test toàn dự án** đều PASS, đối chiếu ví dụ JSON thực tế và nắm rõ logic để bảo vệ.

#### Edge case

Số vị trí có từ khóa: 3.

- Dòng 41: | Ngoại lệ chuỗi rỗng | $S \to \varepsilon$ | $A = S$ (start symbol), $\alpha = \varepsilon$ (`()`), và **$S$ không xuất hiện ở vế phải** của bất kỳ luật nào | `"S -> ε"` | `S0 -> ε` (khi `S0` không ở vế phải) |
- Dòng 43: ### Quy ước thiết kế cho 2 trường hợp biên
- Dòng 299: ## 8. Hạn chế và lưu ý tích hợp

#### Do phuc tap

Số vị trí có từ khóa: 3.

- Dòng 74: ## 5. Thiết kế giải thuật và Độ phức tạp
- Dòng 153: ### 5.3. Độ phức tạp
- Dòng 321: 6. Phân tích độ phức tạp $O(|P| \log |P| + L)$ và lý do phải sắp xếp `sorted` trước khi duyệt.

#### Trich dan

Số vị trí có từ khóa: 11.

- Dòng 45: 1. **Ký hiệu bắt đầu $S$ xuất hiện ở vế phải (chuẩn Hopcroft vs Sipser):**
- Dòng 46: - Trong tài liệu của Hopcroft, Motwani & Ullman [2], luật $S \to SA$ **vẫn hợp lệ** nếu văn phạm **không có** $S \to \varepsilon$. Chỉ khi tồn tại đồng thời $S \to \varepsilon$ và $S$ nằm ở vế phải thì mới có nguy cơ sinh $\varepsilon$ ở giữa dẫn xuất, nên validator báo lỗi `START_ON_RHS_WITH_EPSILON`.
- Dòng 47: - Khác biệt với chuẩn Sipser chặt [1] (cấm $S$ ở vế phải trong mọi trường hợp): pipeline của nhóm áp dụng thống nhất chuẩn **Hopcroft** ở cả `removeEpsilon` (T04) lẫn `validateCNF` (T09) — chỉ sinh `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, nên vừa giữ văn phạm CNF gọn nhất vừa đảm bảo $\varepsilon \in L(G)$ an toàn cho CYK.
- Dòng 291: | `TestValidCNF` | 9 | CNF chuẩn `A->BC`/`A->a`; `S0->ε` không ở RHS; chỉ có `S0->ε`; terminal `id`/`num` + biến `T_ID`/`B1`; `S->SA\|a` (Hopcroft); `Grammar()` rỗng; `V={S}, P={}` và `P={"S": set()}`; biến thừa không có luật | `is_cnf=True`, `violations=[]`, có `warnings` đúng trường hợp rỗng / biến trống | 9/9 khớp | **PASS** |
- Dòng 302: 2. **Khác biệt Hopcroft vs Sipser:** Hiện chấp nhận $S$ ở vế phải khi không có $S \to \varepsilon$. Nếu cần chuyển sang chuẩn Sipser chặt, chỉ cần bổ sung điều kiện kiểm tra `start in rhs` cho mọi luật nhị phân.
- Dòng 317: 2. So sánh chuẩn Hopcroft (đang cài thống nhất ở T04 và T09) với chuẩn Sipser chặt; giải thích vì sao chỉ cần tạo `S0` khi $S \in \text{nullable}$ và $S$ xuất hiện ở vế phải.
- Dòng 340: ## 11. Tài liệu tham khảo
- Dòng 342: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 343: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages - Chomsky Normal Form).
- Dòng 344: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* - Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
- Dòng 353: - **Phần tự kiểm chứng:** Đã trực tiếp kiểm tra các quy ước thiết kế (chuẩn Hopcroft, xử lý văn phạm rỗng, $V \cap \Sigma = \emptyset$), chạy `pytest` xác nhận **53/53 test T09** và **442/442 test toàn dự án** đều PASS, đối chiếu ví dụ JSON thực tế và nắm rõ logic để bảo vệ.

### Nguồn tham khảo được nhắc đến

- Dòng 45: 1. **Ký hiệu bắt đầu $S$ xuất hiện ở vế phải (chuẩn Hopcroft vs Sipser):**
- Dòng 46: - Trong tài liệu của Hopcroft, Motwani & Ullman [2], luật $S \to SA$ **vẫn hợp lệ** nếu văn phạm **không có** $S \to \varepsilon$. Chỉ khi tồn tại đồng thời $S \to \varepsilon$ và $S$ nằm ở vế phải thì mới có nguy cơ sinh $\varepsilon$ ở giữa dẫn xuất, nên validator báo lỗi `START_ON_RHS_WITH_EPSILON`.
- Dòng 47: - Khác biệt với chuẩn Sipser chặt [1] (cấm $S$ ở vế phải trong mọi trường hợp): pipeline của nhóm áp dụng thống nhất chuẩn **Hopcroft** ở cả `removeEpsilon` (T04) lẫn `validateCNF` (T09) — chỉ sinh `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, nên vừa giữ văn phạm CNF gọn nhất vừa đảm bảo $\varepsilon \in L(G)$ an toàn cho CYK.
- Dòng 291: | `TestValidCNF` | 9 | CNF chuẩn `A->BC`/`A->a`; `S0->ε` không ở RHS; chỉ có `S0->ε`; terminal `id`/`num` + biến `T_ID`/`B1`; `S->SA\|a` (Hopcroft); `Grammar()` rỗng; `V={S}, P={}` và `P={"S": set()}`; biến thừa không có luật | `is_cnf=True`, `violations=[]`, có `warnings` đúng trường hợp rỗng / biến trống | 9/9 khớp | **PASS** |
- Dòng 302: 2. **Khác biệt Hopcroft vs Sipser:** Hiện chấp nhận $S$ ở vế phải khi không có $S \to \varepsilon$. Nếu cần chuyển sang chuẩn Sipser chặt, chỉ cần bổ sung điều kiện kiểm tra `start in rhs` cho mọi luật nhị phân.
- Dòng 317: 2. So sánh chuẩn Hopcroft (đang cài thống nhất ở T04 và T09) với chuẩn Sipser chặt; giải thích vì sao chỉ cần tạo `S0` khi $S \in \text{nullable}$ và $S$ xuất hiện ở vế phải.
- Dòng 342: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 343: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages - Chomsky Normal Form).
- Dòng 344: 3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* - Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
- Dòng 345: 4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 08/12/2026).
- Dòng 353: - **Phần tự kiểm chứng:** Đã trực tiếp kiểm tra các quy ước thiết kế (chuẩn Hopcroft, xử lý văn phạm rỗng, $V \cap \Sigma = \emptyset$), chạy `pytest` xác nhận **53/53 test T09** và **442/442 test toàn dự án** đều PASS, đối chiếu ví dụ JSON thực tế và nắm rõ logic để bảo vệ.

### URL được ghi nhận

- https://docs.pytest.org/
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/14

### Tệp mã nguồn và dữ liệu được nhắc đến

- `__init__.py`
- `app/algorithms/cnf/__init__.py`
- `app/algorithms/cnf/validate_cnf.py`
- `binarize.py`
- `remove_unit.py`
- `test_validate_cnf.py`
- `tests/test_app.py`
- `tests/test_cnf_binarize.py`
- `tests/test_cnf_unit.py`
- `tests/test_parser.py`
- `tests/test_parser_epsilon.py`
- `tests/test_parser_errors.py`
- `tests/test_remove_epsilon.py`
- `tests/test_remove_useless.py`
- `tests/test_tokenizer_cnf_sync.py`
- `tests/test_validate_cnf.py`
- `tokenizer.py`
- `validate_cnf.py`

## TV2 - T12-cnf-diagnostics

Nguồn: [T12-cnf-diagnostics.md](../contributions/TV2/T12-cnf-diagnostics.md).

Số dòng: 316.

### Danh sách đề mục

- Dòng 1: T12 - Log và Chẩn đoán từng bước cho Pipeline CFG → CNF (`cnf_diagnostics`)
- Dòng 3: 1. Thông tin task
- Dòng 17: 2. Mục tiêu và phạm vi
- Dòng 19: 2.1. Mục tiêu
- Dòng 26: 2.2. Phạm vi
- Dòng 33: 3. Thiết kế cấu trúc Log & Diagnostics thống nhất
- Dòng 35: 3.1. Vì sao cần lớp chuẩn hóa ở T12?
- Dòng 52: 3.2. Danh sách API công khai
- Dòng 59: 3.3. Đảm bảo bất biến đầu vào (*Immutability*) và tính xác định (*Determinism*)
- Dòng 68: 4. Ví dụ Log JSON thực tế
- Dòng 70: 4.1. Văn phạm hợp lệ đi qua đủ 6 bước
- Dòng 193: 4.2. Văn phạm lỗi cú pháp
- Dòng 220: 5. Kiểm thử và kết quả thực tế
- Dòng 222: 5.1. Môi trường thực thi
- Dòng 228: 5.2. Lệnh chạy kiểm thử
- Dòng 238: 5.3. Bảng tổng hợp kết quả toàn dự án
- Dòng 259: 5.4. Ca biên phát hiện và khắc phục trong quá trình kiểm thử T12
- Dòng 263: 5.5. Ma trận kiểm thử T12 (`tests/test_cnf_diagnostics.py` - 46 test)
- Dòng 275: 6. Hạn chế và hướng tích hợp
- Dòng 284: 7. Nội dung chuẩn bị bảo vệ cá nhân (TV2)
- Dòng 294: 8. Minh chứng
- Dòng 303: 9. Tài liệu tham khảo
- Dòng 313: 10. Khai báo sử dụng AI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 2.

- Dòng 305: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 306: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).

#### Input / Output

Số vị trí có từ khóa: 21.

- Dòng 13: | Đầu ra bàn giao | Module trace & diagnostics, bộ test bất biến input (snapshot/`deepcopy`), ví dụ log JSON thực tế và tài liệu `.md` nêu hạn chế |
- Dòng 21: - Thiết kế **cấu trúc log và chẩn đoán thống nhất** cho mọi bước trong chuỗi chuyển đổi CFG → CNF gồm: văn phạm đầu vào (`input_grammar`), văn phạm đầu ra (`output_grammar`), số luật trước/sau (`rule_count_before`, `rule_count_after`, `rule_delta`), danh sách luật thêm/xóa kèm nguyên nhân (`added_rules`, `removed_rules`), cảnh báo (`warnings`), vi phạm (`violations`) và metadata chuyên biệt của từng bước (`details`).
- Dòng 23: - Đảm bảo và **chứng minh tự động bằng snapshot / `copy.deepcopy`** rằng không có hàm nào trong chuỗi chuyển đổi làm biến đổi trực tiếp đối tượng `Grammar` đầu vào, đồng thời cô lập hoàn toàn bản snapshot trong log khỏi các thao tác sửa đổi trên `output_grammar` sau khi chạy.
- Dòng 49: | `CNFStepDiagnostic` | `step`, `title`, `status` (`changed`/`unchanged`/`passed`/`failed`), `changed`, `input_grammar`, `output_grammar`, `rule_count_before`, `rule_count_after`, `rule_delta`, `added_rules`, `removed_rules`, `warnings`, `violations`, `summary`, `details` | Log chuẩn cho 1 bước; snapshot `input_grammar`/`output_grammar` được sao chép độc lập qua `.to_dict()`. |
- Dòng 50: | `CNFPipelineTrace` | `success`, `is_cnf`, `input_grammar`, `output_grammar`, `total_rules_before`, `total_rules_after`, `total_added_rules`, `total_removed_rules`, `steps`, `warnings`, `errors`, `validation` | Tổng hợp toàn bộ pipeline CFG → CNF, sẵn sàng xuất JSON cho API/UI. |
- Dòng 56: - `run_cnf_pipeline_with_trace(grammar)` (alias `traceCNFPipeline`): kiểm tra đầu vào `Grammar` (`TypeError` nếu sai kiểu), kiểm tra tiền điều kiện CFG (`_check_cfg_preconditions`: `start_symbol` hợp lệ và $V \cap \Sigma = \emptyset$), chạy lần lượt 5 bước biến đổi + `validateCNF`. Nếu bước biến đổi phát sinh `ValueError` hoặc kiểm chứng cuối thất bại, hàm ghi `status="failed"` và trả đầy đủ `errors` + log các bước trước đó thay vì crash.
- Dòng 59: ### 3.3. Đảm bảo bất biến đầu vào (*Immutability*) và tính xác định (*Determinism*)
- Dòng 62: - Mọi hàm lõi T04–T09 và T11 đều tạo `Grammar` mới thay vì sửa trực tiếp `grammar` đầu vào.
- Dòng 63: - Trong `to_dict()` của `CNFStepDiagnostic` và `CNFPipelineTrace`, các cấu trúc lồng nhau (`input_grammar`, `output_grammar`, `details`, `violations`, `errors`) đều được sao chép sâu (`copy.deepcopy`), đảm bảo bên gọi sửa dữ liệu trả về không làm biến dạng log gốc.
- Dòng 72: Đầu vào:
- Dòng 80: Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:
- Dòng 195: Đầu vào `"S -> A B\nA b"` cho kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()`:

#### Thuat toan

Số vị trí có từ khóa: 19.

- Dòng 1: # T12 - Log và Chẩn đoán từng bước cho Pipeline CFG → CNF (`cnf_diagnostics`)
- Dòng 9: | Nhóm công việc | Thuật toán / Diagnostics (CFG -> CNF) |
- Dòng 10: | Module / hàm chính | `app/algorithms/cnf/diagnostics.py`: `DiagnosticRuleChange`, `CNFStepDiagnostic`, `CNFPipelineTrace`, `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`, `run_cnf_pipeline_with_trace` (`traceCNFPipeline`), `convert_cfg_text_to_cnf_with_trace` |
- Dòng 24: - Kiểm thử đủ các kịch bản: văn phạm hợp lệ, văn phạm lỗi (cả lỗi cú pháp văn bản lẫn lỗi cấu trúc `Grammar`), bước không thay đổi (`unchanged`) và toàn bộ pipeline nối tiếp sang `buildCNFIndex` (T11).
- Dòng 29: - **Ngoài phạm vi T12:** Không sửa đổi logic thuật toán gốc của T02–T11 và không sửa `app/routes.py` (giữ ranh giới sạch với T10 và phần tích hợp cuối T21A).
- Dòng 50: | `CNFPipelineTrace` | `success`, `is_cnf`, `input_grammar`, `output_grammar`, `total_rules_before`, `total_rules_after`, `total_added_rules`, `total_removed_rules`, `steps`, `warnings`, `errors`, `validation` | Tổng hợp toàn bộ pipeline CFG → CNF, sẵn sàng xuất JSON cho API/UI. |
- Dòng 55: - **2 hàm chạy toàn pipeline:**
- Dòng 56: - `run_cnf_pipeline_with_trace(grammar)` (alias `traceCNFPipeline`): kiểm tra đầu vào `Grammar` (`TypeError` nếu sai kiểu), kiểm tra tiền điều kiện CFG (`_check_cfg_preconditions`: `start_symbol` hợp lệ và $V \cap \Sigma = \emptyset$), chạy lần lượt 5 bước biến đổi + `validateCNF`. Nếu bước biến đổi phát sinh `ValueError` hoặc kiểm chứng cuối thất bại, hàm ghi `status="failed"` và trả đầy đủ `errors` + log các bước trước đó thay vì crash.
- Dòng 57: - `convert_cfg_text_to_cnf_with_trace(text, start_symbol=None)`: gọi `parseGrammar` trước; nếu lỗi cú pháp trả ngay `CNFPipelineTrace(success=False, is_cnf=False, steps=[], errors=[...])` kèm đủ số dòng/cột và gợi ý sửa từ T03.
- Dòng 63: - Trong `to_dict()` của `CNFStepDiagnostic` và `CNFPipelineTrace`, các cấu trúc lồng nhau (`input_grammar`, `output_grammar`, `details`, `violations`, `errors`) đều được sao chép sâu (`copy.deepcopy`), đảm bảo bên gọi sửa dữ liệu trả về không làm biến dạng log gốc.
- Dòng 261: Ở lần chạy test đầu tiên, ca `test_overlapping_symbol_sets_fails_validation_in_pipeline` phát hiện rằng với `Grammar` dựng thủ công có $V \cap \Sigma \neq \emptyset$ (`variables={"S", "X"}`, `terminals={"X"}`, `S -> X`), bước `removeUnit` hiểu nhầm `S -> X` là luật đơn vị nên xóa đi, rồi `removeUseless` xóa luôn biến `X`, dẫn tới `validateCNF` ở cuối trả `is_cnf = True` và nuốt mất lỗi đầu vào. Sau khi bổ sung hàm kiểm tra tiền điều kiện `_check_cfg_preconditions` ở đầu `run_cnf_pipeline_with_trace` (kiểm tra $V \cap \Sigma = \emptyset$ và `start_symbol` hợp lệ trước khi biến đổi), pipeline chặn lỗi ngay từ đầu, trả `success = False`, `is_cnf = False` và ghi rõ `OVERLAPPING_SYMBOL_SETS` / `INVALID_START_SYMBOL` trong `errors`.
- Dòng 267: | `TestInputImmutabilitySnapshots` | 16 | Chụp `copy.deepcopy` + `to_dict()` trước/sau cho 7 hàm lõi (`addFreshStart`, `removeEpsilon`, `removeUnit`, `removeUseless`, `replaceTerminals`, `binarize`, `validateCNF`), `buildCNFIndex` (T11), 6 hàm `trace_*`, toàn pipeline; kiểm tra sửa `output_grammar` không ảnh hưởng input và snapshot trong log | Input bất biến 100%, `output is not input`, snapshot log cô lập | 16/16 khớp | **PASS** |

#### Ma nguon

Số vị trí có từ khóa: 24.

- Dòng 10: | Module / hàm chính | `app/algorithms/cnf/diagnostics.py`: `DiagnosticRuleChange`, `CNFStepDiagnostic`, `CNFPipelineTrace`, `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`, `run_cnf_pipeline_with_trace` (`traceCNFPipeline`), `convert_cfg_text_to_cnf_with_trace` |
- Dòng 28: - **Trong phạm vi T12:** Cài đặt [diagnostics.py](../../app/algorithms/cnf/diagnostics.py), re-export trong [`__init__.py`](../../app/algorithms/cnf/__init__.py), viết 46 test tự động trong [test_cnf_diagnostics.py](../../tests/test_cnf_diagnostics.py) và biên soạn tài liệu này.
- Dòng 29: - **Ngoài phạm vi T12:** Không sửa đổi logic thuật toán gốc của T02–T11 và không sửa `app/routes.py` (giữ ranh giới sạch với T10 và phần tích hợp cuối T21A).
- Dòng 44: Module `diagnostics.py` chuẩn hóa toàn bộ 6 bước về chung một lược đồ JSON duy nhất:
- Dòng 80: Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:
- Dòng 242: | `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |
- Dòng 243: | `tests/test_parser.py` | T02 (TV5) | 46 | 46 | 0 | — |
- Dòng 244: | `tests/test_parser_errors.py` | T03 (TV5) | 60 | 60 | 0 | — |
- Dòng 245: | `tests/test_remove_epsilon.py` | T04 (TV2) | 52 | 52 | 0 | — |
- Dòng 246: | `tests/test_parser_epsilon.py` | T05 (TV2) | 80 | 80 | 0 | — |
- Dòng 247: | `tests/test_cnf_unit.py` | T06 (TV3) | 20 | 20 | 0 | — |
- Dòng 248: | `tests/test_remove_useless.py` | T07 (TV5) | 70 | 70 | 0 | — |

#### Kiem thu

Số vị trí có từ khóa: 15.

- Dòng 24: - Kiểm thử đủ các kịch bản: văn phạm hợp lệ, văn phạm lỗi (cả lỗi cú pháp văn bản lẫn lỗi cấu trúc `Grammar`), bước không thay đổi (`unchanged`) và toàn bộ pipeline nối tiếp sang `buildCNFIndex` (T11).
- Dòng 49: | `CNFStepDiagnostic` | `step`, `title`, `status` (`changed`/`unchanged`/`passed`/`failed`), `changed`, `input_grammar`, `output_grammar`, `rule_count_before`, `rule_count_after`, `rule_delta`, `added_rules`, `removed_rules`, `warnings`, `violations`, `summary`, `details` | Log chuẩn cho 1 bước; snapshot `input_grammar`/`output_grammar` được sao chép độc lập qua `.to_dict()`. |
- Dòng 220: ## 5. Kiểm thử và kết quả thực tế
- Dòng 226: - Pytest: `9.2.0`
- Dòng 228: ### 5.2. Lệnh chạy kiểm thử
- Dòng 240: | File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
- Dòng 255: | **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T12** | **523** | **523** | **0** | **1.25s** |
- Dòng 259: ### 5.4. Ca biên phát hiện và khắc phục trong quá trình kiểm thử T12
- Dòng 263: ### 5.5. Ma trận kiểm thử T12 (`tests/test_cnf_diagnostics.py` - 46 test)
- Dòng 265: | Nhóm kiểm thử | Số test | Kịch bản kiểm chứng | Expected | Actual | Trạng thái |
- Dòng 268: | `TestStepDiagnostics` | 7 | Kiểm tra chi tiết từng wrapper (`remove_epsilon`, `remove_unit` có chu trình và biến hết luật, `remove_useless` cả 2 pha, `replace_terminals`, `binarize`, `validate_cnf` cả `passed` & `failed`) | Đủ `input_grammar`, `output_grammar`, số luật, `reason`, `warnings`, `details` | 7/7 khớp | **PASS** |
- Dòng 296: - [ ] Ảnh chụp terminal chạy riêng bộ test T12 (`pytest tests/test_cnf_diagnostics.py -v` - **46 passed**): `evidence/T12/t12-task-tests-passed.png`.

#### Edge case

Số vị trí có từ khóa: 4.

- Dòng 13: | Đầu ra bàn giao | Module trace & diagnostics, bộ test bất biến input (snapshot/`deepcopy`), ví dụ log JSON thực tế và tài liệu `.md` nêu hạn chế |
- Dòng 259: ### 5.4. Ca biên phát hiện và khắc phục trong quá trình kiểm thử T12
- Dòng 275: ## 6. Hạn chế và hướng tích hợp
- Dòng 290: 5. Hạn chế về bộ nhớ snapshot $O(\text{steps} \times |P|_{\max})$ và lý do không gắn timestamp/thời gian vào JSON trace để bảo toàn tính xác định (*determinism*).

#### Do phuc tap

Số vị trí có từ khóa: 2.

- Dòng 277: 1. **Chi phí bộ nhớ lưu snapshot ở mỗi bước:** Mỗi `CNFStepDiagnostic` giữ đầy đủ cả `input_grammar` và `output_grammar` dạng `dict` để đảm bảo tính độc lập khi hiển thị/kiểm tra từng bước. Với văn phạm có nhiều biến nullable liên tiếp gây bùng nổ $O(2^k)$ luật, dung lượng JSON trace tăng theo $O(\text{steps} \times |P|_{\max})$. Có thể tối ưu sau bằng cờ tùy chọn chỉ lưu `output_grammar` (vì `steps[i].input_grammar == steps[i-1].output_grammar`).
- Dòng 290: 5. Hạn chế về bộ nhớ snapshot $O(\text{steps} \times |P|_{\max})$ và lý do không gắn timestamp/thời gian vào JSON trace để bảo toàn tính xác định (*determinism*).

#### Trich dan

Số vị trí có từ khóa: 4.

- Dòng 80: Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:
- Dòng 303: ## 9. Tài liệu tham khảo
- Dòng 305: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 306: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).

### Nguồn tham khảo được nhắc đến

- Dòng 80: Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:
- Dòng 305: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
- Dòng 306: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
- Dòng 307: 3. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 10/12/2026).
- Dòng 308: 4. Python Software Foundation (2025). *Python 3.11 Documentation — `copy` & `dataclasses`*. https://docs.python.org/3.11/ (truy cập ngày 10/12/2026).

### URL được ghi nhận

- https://docs.pytest.org/
- https://docs.python.org/3.11/

### Tệp mã nguồn và dữ liệu được nhắc đến

- `__init__.py`
- `app/algorithms/cnf/diagnostics.py`
- `app/routes.py`
- `diagnostics.py`
- `remove_epsilon.py`
- `routes.py`
- `test_cnf_diagnostics.py`
- `tests/test_app.py`
- `tests/test_cnf_binarize.py`
- `tests/test_cnf_diagnostics.py`
- `tests/test_cnf_rule_index.py`
- `tests/test_cnf_unit.py`
- `tests/test_input_ui.py`
- `tests/test_parser.py`
- `tests/test_parser_epsilon.py`
- `tests/test_parser_errors.py`
- `tests/test_remove_epsilon.py`
- `tests/test_remove_useless.py`
- `tests/test_tokenizer_cnf_sync.py`
- `tests/test_validate_cnf.py`

## TV2 - T16-test-cyk

Nguồn: [T16-test-cyk.md](../contributions/TV2/T16-test-cyk.md).

Số dòng: 347.

### Danh sách đề mục

- Dòng 1: T16 — Kiểm thử CYK, So sánh Membership CFG vs CNF & Tổng hợp Độ phức tạp (R13, R20)
- Dòng 3: 1. Thông tin task
- Dòng 17: 2. Mục tiêu và phạm vi
- Dòng 19: 2.1. Mục tiêu
- Dòng 33: 2.2. Phạm vi
- Dòng 40: 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)
- Dòng 58: 4. Ma trận kiểm thử CYK (phục vụ R20)
- Dòng 62: 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`
- Dòng 75: 4.2. Chi tiết các hạng mục kiểm thử trọng tâm (Expected / Actual / Pass–Fail)
- Dòng 92: 5. Báo cáo so sánh Membership giữa CFG gốc và CNF sau chuyển đổi
- Dòng 112: 6. Tổng hợp độ phức tạp và giới hạn thuật toán CYK (phục vụ R13)
- Dòng 116: 6.1. Độ phức tạp thời gian: Lý thuyết vs Cài đặt thực tế
- Dòng 133: 6.2. Độ phức tạp bộ nhớ
- Dòng 138: 6.3. Ảnh hưởng của bước chuyển CFG → CNF lên kích thước văn phạm
- Dòng 146: 6.4. Số liệu đo thời gian chạy thực tế theo độ dài `n` (tái lập bằng script)
- Dòng 178: 6.5. Giới hạn thực tế của CYK và hệ thống hiện tại
- Dòng 187: 7. Kết quả chạy kiểm thử tự động & Phân tích lỗi / khoảng trống
- Dòng 189: 7.1. Lệnh chạy kiểm thử và kết quả toàn dự án
- Dòng 224: 7.2. Báo cáo độ phủ mã nguồn (Code Coverage — `pytest-cov`)
- Dòng 261: 7.3. Lỗi phát hiện, khoảng trống coverage và lưu ý tích hợp
- Dòng 276: 8. Đối chiếu JFLAP cá nhân (TV2)
- Dòng 301: 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)
- Dòng 310: 10. Minh chứng
- Dòng 333: 11. Tài liệu tham khảo
- Dòng 344: 12. Khai báo sử dụng AI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 2.

- Dòng 335: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).
- Dòng 336: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Mục 7.4.4: Testing Membership in a CFL — CYK Algorithm).

#### Input / Output

Số vị trí có từ khóa: 9.

- Dòng 13: | Đầu ra | `tests/test_cyk.py`, `scripts/benchmark_cyk.py`, báo cáo code coverage (`pytest-cov`), file đối chiếu JFLAP `evidence/T16/jflap/t16-cyk-classic.jff`, báo cáo `T16-test-cyk.md` |
- Dòng 28: - Kiểm chứng toàn bộ nội dung bảng DP, cấu trúc trace/backpointer và khả năng tái dựng lại đúng chuỗi đầu vào.
- Dòng 71: | `TestCYKContractsAndDeterminism` | Hợp đồng API & Bất biến | 21 | Nhận `tuple` & alias `runCYK`, từ chối 8 dạng `tokens` sai kiểu/rỗng, từ chối 4 dạng `word` không phải `str`, từ chối đủ 6 lỗi phi CNF lớn, bất biến đầu vào, determinism 3 lần & JSON, đồng nhất với `initialize_cyk` | **21/21 PASS** |
- Dòng 77: | Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
- Dòng 88: | `TC-CYK10` | Hợp đồng & Bất biến | 8 dạng `tokens` sai, 4 dạng `word` sai, 6 lỗi phi CNF (`UNIT_PRODUCTION`, `EPSILON_NOT_START`, `TERMINAL_IN_BINARY`, `LONG_RHS`, `OVERLAPPING_SYMBOL_SETS`, `START_ON_RHS_WITH_EPSILON`), bất biến & determinism 3 lần | Đúng ngoại lệ `TypeError`/`ValueError` kèm mã vi phạm; input không bị mutate; `json.dumps(to_dict())` trùng khớp 3/3 lần | 21/21 ca PASS | **PASS** |
- Dòng 118: Với chuỗi đầu vào $w$ độ dài $n = |w|$ và văn phạm CNF $G = (V, \Sigma, P, S)$:
- Dòng 180: 1. **Bắt buộc văn phạm đầu vào đạt chuẩn CNF:** CYK không chạy trực tiếp trên CFG tùy ý; mọi đầu vào đều phải đi qua 5 bước chuyển đổi CNF, làm tăng `|V|`, `|P|` và khiến cấu trúc cây dẫn xuất CNF khác với cây dẫn xuất CFG ban đầu.
- Dòng 210: | `tests/test_input_ui.py` | T10 | 17 | 17 | 0 |
- Dòng 287: Cách chạy đối chiếu trên JFLAP 7.1: mở file `t16-cyk-classic.jff` → chọn `Input → Multiple Brute Force Parse` → nhập 5 chuỗi bên dưới → nhấn `Run Inputs`:

#### Thuat toan

Số vị trí có từ khóa: 11.

- Dòng 21: - Xây dựng bộ kiểm thử tự động toàn diện `tests/test_cyk.py` cho thuật toán CYK (`T11`, `T13`, `T14`), bao phủ đầy đủ các trường hợp:
- Dòng 31: - Tổng hợp phân tích **độ phức tạp lý thuyết, số liệu thực nghiệm và giới hạn của thuật toán CYK** phục vụ trực tiếp mục báo cáo cuối kỳ **R13** (kết hợp phân tích từ T14 và thực nghiệm đo trên T16).
- Dòng 45: - Cài đặt thuật toán Earley [3] kèm bước tính tập biến `nullable` và cơ chế tiến dấu chấm qua biến nullable (Aycock–Horspool), chạy trực tiếp trên **CFG tổng quát chưa chuyển CNF** (hỗ trợ đồng thời $\varepsilon$-production, đệ quy trái $E \to E + T \mid T$, chu trình đơn vị $A \to B \to A$, ký hiệu vô ích và terminal nhiều ký tự `id`/`num`/toán tử).
- Dòng 46: - Hoàn toàn độc lập với pipeline `CFG → CNF` (T04–T09) và `run_cyk` (T11–T14).
- Dòng 94: Để kiểm chứng rằng toàn bộ pipeline `CFG → CNF` (T04 → T06 → T07 → T08 → T09) bảo toàn chính xác ngôn ngữ khi chạy CYK, T16 chạy so sánh trực tiếp giữa **Earley trên CFG gốc** và **CYK trên CNF sau chuyển đổi** trên **8 văn phạm CFG đa dạng** (bao gồm cả 3 trường hợp start symbol theo chuẩn Hopcroft, đệ quy trái, toán tử, terminal nhiều ký tự, chu trình đơn vị và ngôn ngữ rỗng):
- Dòng 106: | **Tổng** | **8 văn phạm đa dạng** | **Đủ mọi bước của pipeline CNF + CYK** | — | — | **75 (36 / 39)** | **75/75 (100%)** | **6.86 ms** |
- Dòng 112: ## 6. Tổng hợp độ phức tạp và giới hạn thuật toán CYK (phục vụ R13)
- Dòng 114: Mục này tổng hợp phân tích cấu trúc thuật toán từ **T14** (`docs/contributions/TV1/T14-cyk-core.md`, `app/algorithms/cyk/core.py`) cùng số liệu đo thực nghiệm trực tiếp trong **T16**.
- Dòng 127: - **Theo cài đặt lập chỉ mục `pairIndex` trong dự án (T11 + T14):** tại mỗi bộ ba `(length, start, split)`, thuật toán chỉ duyệt các cặp `(B, C) ∈ cell(start, split) × cell(start + split, length - split)` và tra cứu bảng băm `pair_index[(B, C)]` trong $O(1)$ trung bình. Đặt $m \le |V|$ là số biến tối đa trong một ô và $k \le |V|$ là số biến tối đa sinh cùng một cặp `(B, C)`, chi phí tra cứu và điền bảng là $O(n^3 \cdot m^2 \cdot k)$ (nhanh hơn rõ rệt khi bảng thưa, $m \ll |V|$). Trong trường hợp xấu nhất khi mọi ô chứa nhiều biến, cận trên vẫn bị chặn bởi $O(n^3 \cdot |P|)$ cho phần điền tập biến (vì mỗi luật $A \to BC \in P$ chỉ kích hoạt tối đa 1 lần cho mỗi bộ ba `(length, start, split)`).
- Dòng 216: | `tests/test_cnf_pipeline_integration.py` | T15 | 28 | 28 | 0 |
- Dòng 303: 1. **Cách chứng minh CFG gốc và CNF sau chuyển đổi có cùng ngôn ngữ trong kiểm thử tự động:** Giải thích cơ chế *Test Oracle* độc lập bằng thuật toán Earley (`earley_accepts`) chạy trực tiếp trên CFG thô (hỗ trợ cả `ε`, đệ quy trái, chu trình đơn vị) rồi đối chiếu với `run_cyk` trên CNF qua 8 văn phạm (75 cặp chọn lọc + 381 phép kiểm tra vét cạn độ dài `0..6`).

#### Ma nguon

Số vị trí có từ khóa: 59.

- Dòng 13: | Đầu ra | `tests/test_cyk.py`, `scripts/benchmark_cyk.py`, báo cáo code coverage (`pytest-cov`), file đối chiếu JFLAP `evidence/T16/jflap/t16-cyk-classic.jff`, báo cáo `T16-test-cyk.md` |
- Dòng 21: - Xây dựng bộ kiểm thử tự động toàn diện `tests/test_cyk.py` cho thuật toán CYK (`T11`, `T13`, `T14`), bao phủ đầy đủ các trường hợp:
- Dòng 35: - **Trong phạm vi T16:** Thiết kế và triển khai `tests/test_cyk.py`, chuẩn bị file mẫu JFLAP `t16-cyk-classic.jff`, chạy kiểm thử hồi quy toàn dự án, đo thời gian thực thi thực tế phục vụ R13 và lập báo cáo `T16-test-cyk.md`.
- Dòng 36: - **Ngoài phạm vi T16:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (vì kiểm thử tự động xác nhận `app/algorithms/cyk/` không có lỗi đúng đắn). Dựng cây dẫn xuất trực quan (T18), giao diện bảng CYK (T19/T20) và benchmark quy mô lớn toàn hệ thống (T23) thuộc phạm vi các task tiếp theo.
- Dòng 42: Để bảo đảm tính khách quan và không rơi vào kiểm thử vòng tròn (lấy kết quả của chính CYK làm đáp án), `tests/test_cyk.py` dùng **4 cơ chế Test Oracle độc lập**:
- Dòng 45: - Cài đặt thuật toán Earley [3] kèm bước tính tập biến `nullable` và cơ chế tiến dấu chấm qua biến nullable (Aycock–Horspool), chạy trực tiếp trên **CFG tổng quát chưa chuyển CNF** (hỗ trợ đồng thời $\varepsilon$-production, đệ quy trái $E \to E + T \mid T$, chu trình đơn vị $A \to B \to A$, ký hiệu vô ích và terminal nhiều ký tự `id`/`num`/toán tử).
- Dòng 60: File `tests/test_cyk.py` gồm **7 lớp kiểm thử** với tổng cộng **73 ca kiểm thử tự động** (`73/73 PASS` trong `0.47s`).
- Dòng 62: ### 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`
- Dòng 73: | **Tổng cộng (`tests/test_cyk.py`)** | **Toàn bộ R20** | **73** | **Phủ đủ các nhóm kịch bản yêu cầu (code coverage đo riêng ở Mục 7.2)** | **73/73 PASS** |
- Dòng 114: Mục này tổng hợp phân tích cấu trúc thuật toán từ **T14** (`docs/contributions/TV1/T14-cyk-core.md`, `app/algorithms/cyk/core.py`) cùng số liệu đo thực nghiệm trực tiếp trong **T16**.
- Dòng 116: ### 6.1. Độ phức tạp thời gian: Lý thuyết vs Cài đặt thực tế
- Dòng 127: - **Theo cài đặt lập chỉ mục `pairIndex` trong dự án (T11 + T14):** tại mỗi bộ ba `(length, start, split)`, thuật toán chỉ duyệt các cặp `(B, C) ∈ cell(start, split) × cell(start + split, length - split)` và tra cứu bảng băm `pair_index[(B, C)]` trong $O(1)$ trung bình. Đặt $m \le |V|$ là số biến tối đa trong một ô và $k \le |V|$ là số biến tối đa sinh cùng một cặp `(B, C)`, chi phí tra cứu và điền bảng là $O(n^3 \cdot m^2 \cdot k)$ (nhanh hơn rõ rệt khi bảng thưa, $m \ll |V|$). Trong trường hợp xấu nhất khi mọi ô chứa nhiều biến, cận trên vẫn bị chặn bởi $O(n^3 \cdot |P|)$ cho phần điền tập biến (vì mỗi luật $A \to BC \in P$ chỉ kích hoạt tối đa 1 lần cho mỗi bộ ba `(length, start, split)`).

#### Kiem thu

Số vị trí có từ khóa: 40.

- Dòng 1: # T16 — Kiểm thử CYK, So sánh Membership CFG vs CNF & Tổng hợp Độ phức tạp (R13, R20)
- Dòng 9: | Nhóm công việc | Kiểm thử (`Kiểm thử & đánh giá`) |
- Dòng 13: | Đầu ra | `tests/test_cyk.py`, `scripts/benchmark_cyk.py`, báo cáo code coverage (`pytest-cov`), file đối chiếu JFLAP `evidence/T16/jflap/t16-cyk-classic.jff`, báo cáo `T16-test-cyk.md` |
- Dòng 21: - Xây dựng bộ kiểm thử tự động toàn diện `tests/test_cyk.py` cho thuật toán CYK (`T11`, `T13`, `T14`), bao phủ đầy đủ các trường hợp:
- Dòng 35: - **Trong phạm vi T16:** Thiết kế và triển khai `tests/test_cyk.py`, chuẩn bị file mẫu JFLAP `t16-cyk-classic.jff`, chạy kiểm thử hồi quy toàn dự án, đo thời gian thực thi thực tế phục vụ R13 và lập báo cáo `T16-test-cyk.md`.
- Dòng 36: - **Ngoài phạm vi T16:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (vì kiểm thử tự động xác nhận `app/algorithms/cyk/` không có lỗi đúng đắn). Dựng cây dẫn xuất trực quan (T18), giao diện bảng CYK (T19/T20) và benchmark quy mô lớn toàn hệ thống (T23) thuộc phạm vi các task tiếp theo.
- Dòng 40: ## 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)
- Dòng 42: Để bảo đảm tính khách quan và không rơi vào kiểm thử vòng tròn (lấy kết quả của chính CYK làm đáp án), `tests/test_cyk.py` dùng **4 cơ chế Test Oracle độc lập**:
- Dòng 58: ## 4. Ma trận kiểm thử CYK (phục vụ R20)
- Dòng 60: File `tests/test_cyk.py` gồm **7 lớp kiểm thử** với tổng cộng **73 ca kiểm thử tự động** (`73/73 PASS` trong `0.47s`).
- Dòng 62: ### 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`
- Dòng 64: | Nhóm kiểm thử (Class) | Phân loại | Số test | Nội dung bao phủ chính | Kết quả |

#### Edge case

Số vị trí có từ khóa: 3.

- Dòng 88: | `TC-CYK10` | Hợp đồng & Bất biến | 8 dạng `tokens` sai, 4 dạng `word` sai, 6 lỗi phi CNF (`UNIT_PRODUCTION`, `EPSILON_NOT_START`, `TERMINAL_IN_BINARY`, `LONG_RHS`, `OVERLAPPING_SYMBOL_SETS`, `START_ON_RHS_WITH_EPSILON`), bất biến & determinism 3 lần | Đúng ngoại lệ `TypeError`/`ValueError` kèm mã vi phạm; input không bị mutate; `json.dumps(to_dict())` trùng khớp 3/3 lần | 21/21 ca PASS | **PASS** |
- Dòng 181: 2. **Hạn chế mở rộng theo độ dài chuỗi $n$:** Với độ phức tạp $O(n^3)$ về thời gian và $O(n^2 \cdot |V|)$ về bộ nhớ bảng DP, CYK rất phù hợp cho minh họa học thuật và chuỗi ngắn/vừa ($n \le 40\text{–}50$), nhưng không thích hợp để phân tích tệp mã nguồn hàng nghìn token như trình biên dịch thực tế (thường dùng LL/LR với độ phức tạp tuyến tính $O(n)$).
- Dòng 183: 4. **Ngoại lệ chuỗi rỗng $\varepsilon$:** Vòng lặp chính của CYK chỉ xử lý chuỗi độ dài $n \ge 1$; chuỗi rỗng được kiểm tra riêng qua luật `S -> ε` (hoặc `S0 -> ε`) ở bước kết luận.

#### Do phuc tap

Số vị trí có từ khóa: 11.

- Dòng 1: # T16 — Kiểm thử CYK, So sánh Membership CFG vs CNF & Tổng hợp Độ phức tạp (R13, R20)
- Dòng 12: | Mục báo cáo liên quan | **R20** (*Thiết kế bộ test CYK*), **R13** (*Độ phức tạp và giới hạn CYK*, tổng hợp từ T14 & T16) |
- Dòng 31: - Tổng hợp phân tích **độ phức tạp lý thuyết, số liệu thực nghiệm và giới hạn của thuật toán CYK** phục vụ trực tiếp mục báo cáo cuối kỳ **R13** (kết hợp phân tích từ T14 và thực nghiệm đo trên T16).
- Dòng 72: | `TestCYKComplexitySanity` | Kiểm chứng hình học & End-to-end | 6 | Tổng số ô bảng luôn đúng $\frac{n(n+1)}{2}$ với $n \in \{0, 1, 5, 10, 20\}$; kiểm chứng vòng tròn `convert_cfg_text → run_cyk_word` | **6/6 PASS** |
- Dòng 112: ## 6. Tổng hợp độ phức tạp và giới hạn thuật toán CYK (phục vụ R13)
- Dòng 116: ### 6.1. Độ phức tạp thời gian: Lý thuyết vs Cài đặt thực tế
- Dòng 133: ### 6.2. Độ phức tạp bộ nhớ
- Dòng 135: - **Bảng DP tam giác:** Có đúng $\frac{n(n+1)}{2}$ ô, mỗi ô lưu tập con các biến $\subseteq V$, nên bộ nhớ bảng là $O(n^2 \cdot |V|)$.
- Dòng 181: 2. **Hạn chế mở rộng theo độ dài chuỗi $n$:** Với độ phức tạp $O(n^3)$ về thời gian và $O(n^2 \cdot |V|)$ về bộ nhớ bảng DP, CYK rất phù hợp cho minh họa học thuật và chuỗi ngắn/vừa ($n \le 40\text{–}50$), nhưng không thích hợp để phân tích tệp mã nguồn hàng nghìn token như trình biên dịch thực tế (thường dùng LL/LR với độ phức tạp tuyến tính $O(n)$).
- Dòng 305: 3. **Giải thích độ phức tạp và giới hạn CYK (R13):** Phân biệt mô hình sách giáo khoa $O(n^3 |P|)$ và mô hình lập chỉ mục `pairIndex` $O(n^3 \cdot m^2 \cdot k)$, phân tích bộ nhớ bảng $O(n^2 |V|)$ vs `trace` $O(n^3 |V|^3)$, ảnh hưởng của việc phình luật sau CNF và dẫn chứng bảng đo thực tế từ `scripts/benchmark_cyk.py` (vì sao `a^k b^k` tăng `7.57×` còn `S -> SS | a` tăng `12.29×` khi `n` tăng từ `20 → 40`, và vì sao nhánh `core.py:126->110` là nhánh chết khi đo bằng `pytest-cov`).
- Dòng 335: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).

#### Trich dan

Số vị trí có từ khóa: 7.

- Dòng 94: Để kiểm chứng rằng toàn bộ pipeline `CFG → CNF` (T04 → T06 → T07 → T08 → T09) bảo toàn chính xác ngôn ngữ khi chạy CYK, T16 chạy so sánh trực tiếp giữa **Earley trên CFG gốc** và **CYK trên CNF sau chuyển đổi** trên **8 văn phạm CFG đa dạng** (bao gồm cả 3 trường hợp start symbol theo chuẩn Hopcroft, đệ quy trái, toán tử, terminal nhiều ký tự, chu trình đơn vị và ngôn ngữ rỗng):
- Dòng 98: | `G1` | `S -> a S b \| a b` | $a^n b^n\ (n \ge 1)$, TH1 Hopcroft (không tạo `S0`) | `1`, `2` | `4`, `5`, `S` | 11 (4 / 7) | **11/11 (100%)** | `0.90 ms` |
- Dòng 99: | `G2` | `S -> a S b \| ε` | $a^n b^n\ (n \ge 0)$, TH3 Hopcroft (tạo `S0 -> S \| ε`) | `1`, `2` | `6`, `9`, `S0` | 10 (4 / 6) | **10/10 (100%)** | `0.66 ms` |
- Dòng 100: | `G3` | `S -> a A b \| B \| ε; A -> a A \| a; B -> C; C -> c; U -> z` | Tổng hợp `ε` + unit + useless, TH2 Hopcroft (giữ `S -> ε`) | `5`, `8` | `5`, `8`, `S` | 11 (5 / 6) | **11/11 (100%)** | `1.05 ms` |
- Dòng 333: ## 11. Tài liệu tham khảo
- Dòng 335: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).
- Dòng 336: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Mục 7.4.4: Testing Membership in a CFL — CYK Algorithm).

### Nguồn tham khảo được nhắc đến

- Dòng 94: Để kiểm chứng rằng toàn bộ pipeline `CFG → CNF` (T04 → T06 → T07 → T08 → T09) bảo toàn chính xác ngôn ngữ khi chạy CYK, T16 chạy so sánh trực tiếp giữa **Earley trên CFG gốc** và **CYK trên CNF sau chuyển đổi** trên **8 văn phạm CFG đa dạng** (bao gồm cả 3 trường hợp start symbol theo chuẩn Hopcroft, đệ quy trái, toán tử, terminal nhiều ký tự, chu trình đơn vị và ngôn ngữ rỗng):
- Dòng 98: | `G1` | `S -> a S b \| a b` | $a^n b^n\ (n \ge 1)$, TH1 Hopcroft (không tạo `S0`) | `1`, `2` | `4`, `5`, `S` | 11 (4 / 7) | **11/11 (100%)** | `0.90 ms` |
- Dòng 99: | `G2` | `S -> a S b \| ε` | $a^n b^n\ (n \ge 0)$, TH3 Hopcroft (tạo `S0 -> S \| ε`) | `1`, `2` | `6`, `9`, `S0` | 10 (4 / 6) | **10/10 (100%)** | `0.66 ms` |
- Dòng 100: | `G3` | `S -> a A b \| B \| ε; A -> a A \| a; B -> C; C -> c; U -> z` | Tổng hợp `ε` + unit + useless, TH2 Hopcroft (giữ `S -> ε`) | `5`, `8` | `5`, `8`, `S` | 11 (5 / 6) | **11/11 (100%)** | `1.05 ms` |
- Dòng 335: 1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).
- Dòng 336: 2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Mục 7.4.4: Testing Membership in a CFL — CYK Algorithm).
- Dòng 338: 4. Rodger, S. H., & Finley, T. W. (2006). *JFLAP: An Interactive Formal Languages and Automata Package*. Jones & Bartlett Learning. (JFLAP 7.1 — Brute Force Parse).
- Dòng 339: 5. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. Truy cập tại https://docs.pytest.org/.

### URL được ghi nhận

- https://docs.pytest.org/
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30/checks

### Tệp mã nguồn và dữ liệu được nhắc đến

- `__init__.py`
- `app/algorithms/cyk/core.py`
- `core.py`
- `initialization.py`
- `pytest -v tests/test_cyk.py`
- `rule_index.py`
- `scripts/benchmark_cyk.py`
- `tests/test_app.py`
- `tests/test_cnf_binarize.py`
- `tests/test_cnf_diagnostics.py`
- `tests/test_cnf_pipeline_integration.py`
- `tests/test_cnf_rule_index.py`
- `tests/test_cnf_unit.py`
- `tests/test_cyk.py`
- `tests/test_cyk_core.py`
- `tests/test_cyk_initialization.py`
- `tests/test_input_ui.py`
- `tests/test_parser.py`
- `tests/test_parser_epsilon.py`
- `tests/test_parser_errors.py`
- `tests/test_remove_epsilon.py`
- `tests/test_remove_useless.py`
- `tests/test_tokenizer_cnf_sync.py`
- `tests/test_validate_cnf.py`

## TV3 - T06-remove-unit

Nguồn: [T06-remove-unit.md](../contributions/TV3/T06-remove-unit.md).

Số dòng: 326.

### Danh sách đề mục

- Dòng 1: T06 - Loại Bỏ Luật Sinh Đơn Vị Bằng Unit-Closure (Remove Unit Productions)
- Dòng 3: 1. Thông tin task
- Dòng 19: 2. Mục tiêu
- Dòng 33: 3. Cơ sở lý thuyết
- Dòng 35: 3.1. Định nghĩa Luật Sinh Đơn Vị (Unit Production)
- Dòng 47: 3.2. Khái niệm Bao Đóng Đơn Vị (Unit-Closure)
- Dòng 58: 3.3. Định lý Khử Luật Sinh Đơn Vị
- Dòng 72: 4. Thiết kế giải thuật & Cấu trúc dữ liệu
- Dòng 74: 4.1. Cấu trúc dữ liệu
- Dòng 88: 4.2. Luồng thuật toán (Pseudocode)
- Dòng 123: 5. Cài đặt chi tiết (Code Walkthrough)
- Dòng 128: 5.1. Nhận diện luật đơn vị
- Dòng 136: 5.2. Tính toán Unit-Closure bằng BFS
- Dòng 161: 5.3. Xử lý chu trình và tái tạo luật sinh
- Dòng 177: 6. Phân tích độ phức tạp thuật toán
- Dòng 185: 6.1. Độ phức tạp thời gian (Time Complexity)
- Dòng 203: 6.2. Độ phức tạp không gian (Space Complexity)
- Dòng 215: 7. Kịch bản kiểm thử & Edge Cases
- Dòng 220: 7.1. Bảng ma trận kiểm thử
- Dòng 241: 7.2. Kết quả chạy Pytest
- Dòng 280: 7.3. Minh chứng & Pull Request
- Dòng 295: 8. Chuẩn bị nội dung bảo vệ đồ án (Oral Defense Q&A)
- Dòng 297: Câu hỏi 1: Tại sao phải tính Unit-Closure thay vì chỉ duyệt thay thế từng bước một?
- Dòng 302: Câu hỏi 2: Thứ tự chuẩn hóa CNF có ảnh hưởng đến việc loại bỏ unit production không?
- Dòng 312: Câu hỏi 3: Nếu văn phạm có biến $B$ chỉ có luật $A \to B$ mà $B$ không có luật sinh nào thì sao?
- Dòng 318: 9. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 4.

- Dòng 33: ## 3. Cơ sở lý thuyết
- Dòng 35: ### 3.1. Định nghĩa Luật Sinh Đơn Vị (Unit Production)
- Dòng 58: ### 3.3. Định lý Khử Luật Sinh Đơn Vị
- Dòng 60: **Định lý:**

#### Input / Output

Số vị trí có từ khóa: 5.

- Dòng 15: | Đầu ra bàn giao | `removeUnit + log`, bộ unit test, phân tích độ phức tạp, báo cáo đóng góp cá nhân |
- Dòng 222: | STT | Hàm kiểm thử | Kịch bản / Input | Kỳ vọng | Kết quả |
- Dòng 234: | 11 | `test_remove_unit_immutability` | Kiểm tra văn phạm truyền vào hàm | Đối tượng đầu vào không bị biến đổi đột biến (pure function) | PASSED |
- Dòng 236: | 13 | `test_remove_unit_invalid_input` | `None`, `"S -> A"`, `123`, `[]` (4 cases) | Ném `TypeError` rõ ràng khi đầu vào sai kiểu | PASSED |
- Dòng 324: - [x] Viết 20 test case chuyên sâu (bao gồm input validation, idempotence, `RemoveUnitResult` dataclass và tích hợp T04 $\to$ T06) đạt 100% pass rate.

#### Thuat toan

Số vị trí có từ khóa: 8.

- Dòng 9: | Nhóm công việc | Thuật toán cốt lõi (Core Algorithm - CNF Transformation) |
- Dòng 25: 2. Tính toán bao đóng đơn vị ($\text{Unit-Closure}$) cho từng biến $A \in V$ sử dụng thuật toán duyệt đồ thị (BFS).
- Dòng 72: ## 4. Thiết kế giải thuật & Cấu trúc dữ liệu
- Dòng 88: ### 4.2. Luồng thuật toán (Pseudocode)
- Dòng 125: Toàn bộ thuật toán được đóng gói tại file:
- Dòng 177: ## 6. Phân tích độ phức tạp thuật toán
- Dòng 299: > Nếu duyệt thay thế từng bước đơn lẻ (ví dụ gặp $A \to B$ thì thay $B$ bằng vế phải của $B$), trong trường hợp có chu trình như $A \to B$ và $B \to A$, thuật toán thay thế tham lam sẽ rơi vào **vòng lặp vô tận (infinite recursion / loop)** hoặc sinh ra các luật tự lặp như $A \to A$.
- Dòng 300: > Phương pháp **Unit-Closure** giải quyết bài toán ở mức đồ thị: tính tập hợp tất cả các biến $B$ mà $A$ có thể dẫn xuất đến. Bằng cách dùng BFS/DFS trên tập hữu hạn các đỉnh $V$, thuật toán luôn dừng, xử lý chu trình tự nhiên mà không bao giờ bị đệ quy vô hạn.

#### Ma nguon

Số vị trí có từ khóa: 4.

- Dòng 88: ### 4.2. Luồng thuật toán (Pseudocode)
- Dòng 123: ## 5. Cài đặt chi tiết (Code Walkthrough)
- Dòng 126: [`app/algorithms/cnf/remove_unit.py`](../../app/algorithms/cnf/remove_unit.py)
- Dòng 218: [`tests/test_cnf_unit.py`](../../tests/test_cnf_unit.py)

#### Kiem thu

Số vị trí có từ khóa: 26.

- Dòng 29: 6. Đạt độ bao phủ kiểm thử cao bằng Pytest với các trường hợp biên nghiêm ngặt.
- Dòng 215: ## 7. Kịch bản kiểm thử & Edge Cases
- Dòng 217: Bộ kiểm thử được viết độc lập tại:
- Dòng 220: ### 7.1. Bảng ma trận kiểm thử
- Dòng 222: | STT | Hàm kiểm thử | Kịch bản / Input | Kỳ vọng | Kết quả |
- Dòng 224: | 1 | `test_is_unit_production` | `("A",)`, `("a",)`, `("A","B")`, `()` | Nhận diện chính xác chỉ luật có 1 biến | PASSED |
- Dòng 225: | 2 | `test_remove_unit_simple` | $S \to A \mid b$, $A \to a$ | $S \to a \mid b$, $A \to a$; UNIT(S)={A,S} | PASSED |
- Dòng 226: | 3 | `test_remove_unit_long_chain` | $S \to A \to B \to C \to d \mid e$ | Mọi biến đều có $\{d, e\}$, không còn luật đơn vị | PASSED |
- Dòng 227: | 4 | `test_remove_unit_cycle_two_variables` | $A \to B \mid a$, $B \to A \mid b$ | $A \to a \mid b$, $B \to a \mid b$, phát hiện chu trình | PASSED |
- Dòng 228: | 5 | `test_remove_unit_cycle_three_variables` | $S \to A \to B \to S$, $B \to c$ | $S, A, B$ đều sinh $c$, không vòng lặp vô tận | PASSED |
- Dòng 229: | 6 | `test_remove_unit_self_loop` | $A \to A \mid a$ | $A \to a$, tự vòng lặp bị xóa sạch | PASSED |
- Dòng 230: | 7 | `test_remove_unit_no_unit_productions` | $S \to AB \mid a$, $A \to b$ | Văn phạm không có luật đơn vị giữ nguyên không đổi | PASSED |

#### Edge case

Số vị trí có từ khóa: 2.

- Dòng 29: 6. Đạt độ bao phủ kiểm thử cao bằng Pytest với các trường hợp biên nghiêm ngặt.
- Dòng 215: ## 7. Kịch bản kiểm thử & Edge Cases

#### Do phuc tap

Số vị trí có từ khóa: 6.

- Dòng 15: | Đầu ra bàn giao | `removeUnit + log`, bộ unit test, phân tích độ phức tạp, báo cáo đóng góp cá nhân |
- Dòng 177: ## 6. Phân tích độ phức tạp thuật toán
- Dòng 185: ### 6.1. Độ phức tạp thời gian (Time Complexity)
- Dòng 199: **Tổng độ phức tạp thời gian:**
- Dòng 203: ### 6.2. Độ phức tạp không gian (Space Complexity)
- Dòng 210: **Tổng độ phức tạp không gian:**

#### Trich dan

Số vị trí có từ khóa: 1.

- Dòng 304: > Có. Thứ tự chuẩn hóa tiêu chuẩn theo giáo trình UEH (Chương 4 & 5) là:

### Nguồn tham khảo được nhắc đến

- Dòng 304: > Có. Thứ tự chuẩn hóa tiêu chuẩn theo giáo trình UEH (Chương 4 & 5) là:

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cnf/remove_unit.py`
- `tests/test_cnf_unit.py`

## TV3 - T08-terminal-binarization

Nguồn: [T08-terminal-binarization.md](../contributions/TV3/T08-terminal-binarization.md).

Số dòng: 152.

### Danh sách đề mục

- Dòng 1: T08 - Thay Thế Terminal Và Nhị Phân Hóa (Replace Terminals & Binarization)
- Dòng 3: 1. Thông tin task
- Dòng 20: 2. Mục tiêu
- Dòng 32: 3. Cơ sở lý thuyết & Ví dụ minh họa
- Dòng 34: 3.1. Định nghĩa Dạng chuẩn Chomsky (CNF)
- Dòng 41: 3.2. Ví dụ minh họa từng bước
- Dòng 76: 4. Thiết kế giải thuật & Độ phức tạp
- Dòng 80: 4.1. Đảm bảo tên biến trung gian duy nhất
- Dòng 86: 4.2. Độ phức tạp thuật toán
- Dòng 94: 5. Kịch bản kiểm thử & Kết quả
- Dòng 117: Kết quả chạy Pytest thực tế
- Dòng 129: Minh chứng & Pull Request
- Dòng 145: 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 2.

- Dòng 32: ## 3. Cơ sở lý thuyết & Ví dụ minh họa
- Dòng 34: ### 3.1. Định nghĩa Dạng chuẩn Chomsky (CNF)

#### Input / Output

Số vị trí có từ khóa: 3.

- Dòng 16: | Đầu ra bàn giao | `replaceTerminals`, `binarize`, unit tests, ví dụ minh họa, file `.md` |
- Dòng 28: 4. Giữ nguyên ngôn ngữ sinh ra ($L(G') = L(G)$), loại bỏ luật trùng lặp, bảo toàn tính bất biến đầu vào (immutability) và ghi log chi tiết trước/sau.
- Dòng 108: | 9 | `test_invalid_input_raises_type_error` | Ném `TypeError` với `None`, chuỗi, số, list (4 cases) | PASSED |

#### Thuat toan

Số vị trí có từ khóa: 5.

- Dòng 9: | Nhóm công việc | Thuật toán cốt lõi (Core Algorithm - CNF Transformation) |
- Dòng 76: ## 4. Thiết kế giải thuật & Độ phức tạp
- Dòng 78: Toàn bộ thuật toán được cài đặt tại [`app/algorithms/cnf/binarize.py`](../../app/algorithms/cnf/binarize.py) và export tại [`app/algorithms/cnf/__init__.py`](../../app/algorithms/cnf/__init__.py).
- Dòng 86: ### 4.2. Độ phức tạp thuật toán
- Dòng 115: | 16 | `test_full_cnf_pipeline_integration` | Tích hợp toàn pipeline `parseGrammar -> T04 -> T06 -> T07 -> T08` (3 cases) | PASSED |

#### Ma nguon

Số vị trí có từ khóa: 2.

- Dòng 78: Toàn bộ thuật toán được cài đặt tại [`app/algorithms/cnf/binarize.py`](../../app/algorithms/cnf/binarize.py) và export tại [`app/algorithms/cnf/__init__.py`](../../app/algorithms/cnf/__init__.py).
- Dòng 96: Bộ kiểm thử được đặt tại [`tests/test_cnf_binarize.py`](../../tests/test_cnf_binarize.py) gồm 17 test cases:

#### Kiem thu

Số vị trí có từ khóa: 24.

- Dòng 94: ## 5. Kịch bản kiểm thử & Kết quả
- Dòng 96: Bộ kiểm thử được đặt tại [`tests/test_cnf_binarize.py`](../../tests/test_cnf_binarize.py) gồm 17 test cases:
- Dòng 98: | STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
- Dòng 100: | 1 | `test_replace_terminals_mixed_and_reuse` | Thay terminal xen biến và tái sử dụng biến trung gian | PASSED |
- Dòng 101: | 2 | `test_replace_terminals_name_collision` | Tránh trùng khi `T_A` đã tồn tại sẵn trong văn phạm | PASSED |
- Dòng 102: | 3 | `test_replace_terminals_multichar_and_symbols` | Terminal nhiều ký tự (`id`) và ký tự đặc biệt (`+`) | PASSED |
- Dòng 103: | 4 | `test_binarize_long_production` | Binarize luật dài 4 biến thành chuỗi nhị phân chuẩn CNF | PASSED |
- Dòng 104: | 5 | `test_binarize_name_collision_with_existing_b1_b2` | Tránh trùng khi `B1`, `B2` đã tồn tại sẵn | PASSED |
- Dòng 105: | 6 | `test_already_cnf_grammar_unchanged` | Grammar đã đúng CNF giữ nguyên không tạo biến thừa | PASSED |
- Dòng 106: | 7 | `test_small_grammar_with_epsilon` | Grammar nhỏ `S -> a \| ε` giữ nguyên hoàn toàn | PASSED |
- Dòng 107: | 8 | `test_immutability_and_idempotence` | Bảo toàn grammar gốc và chạy lặp 2 lần không đổi | PASSED |
- Dòng 108: | 9 | `test_invalid_input_raises_type_error` | Ném `TypeError` với `None`, chuỗi, số, list (4 cases) | PASSED |

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 2.

- Dòng 76: ## 4. Thiết kế giải thuật & Độ phức tạp
- Dòng 86: ### 4.2. Độ phức tạp thuật toán

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cnf/__init__.py`
- `app/algorithms/cnf/binarize.py`
- `tests/test_cnf_binarize.py`

## TV3 - T10-cfg-input-ui

Nguồn: [T10-cfg-input-ui.md](../contributions/TV3/T10-cfg-input-ui.md).

Số dòng: 130.

### Danh sách đề mục

- Dòng 1: T10 - Giao Diện Nhập CFG, Ví Dụ Mẫu & Hiển Thị Lỗi Theo Dòng (Input Panel)
- Dòng 3: 1. Thông tin task
- Dòng 17: 2. Mục tiêu & Yêu cầu đáp ứng Rubric
- Dòng 38: 3. Các file mã nguồn liên quan
- Dòng 48: 4. Kịch bản Demo giao diện
- Dòng 77: 5. Kết quả kiểm thử tự động
- Dòng 106: Ảnh minh chứng giao diện & kiểm thử
- Dòng 125: 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 17.

- Dòng 1: # T10 - Giao Diện Nhập CFG, Ví Dụ Mẫu & Hiển Thị Lỗi Theo Dòng (Input Panel)
- Dòng 10: | Đầu ra | Input Panel (HTML/CSS/JS), API `/api/parse`, `/api/cnf`, `/api/cyk`, unit test, kịch bản demo, báo cáo `.md` |
- Dòng 11: | Nhánh GitHub | `feature/T10-cfg-input-ui` |
- Dòng 23: 2. **Validate bắt buộc, hiển thị lỗi đúng dòng và giữ lại input để người dùng sửa:**
- Dòng 30: - Khu vực **Hướng dẫn cú pháp CFG nhanh** dạng thu gọn (`<details>`) ngay trong Input Panel.
- Dòng 31: 4. **Kiểm tra với input dài, màn hình nhỏ, lỗi nhiều dòng và thao tác lặp:**
- Dòng 41: - [`app/templates/index.html`](../../app/templates/index.html): Giao diện Input Panel và Result Panel.
- Dòng 44: - [`tests/test_input_ui.py`](../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.
- Dòng 62: 3. **Kịch bản 3 — Lỗi nhiều dòng & Giữ lại input để sửa:**
- Dòng 68: - Nhập chuỗi hợp lệ hoặc `ε`, bấm **Chạy CYK** $\to$ chuẩn hóa CNF thành công và hiển thị rõ trạng thái *"CYK chưa tích hợp (đã chuẩn bị CNF)"* (**Lưu ý phạm vi:** T10 chỉ chuẩn bị dữ liệu đầu vào, CNF và token cho CYK; kết quả Accepted/Rejected và bảng DP thuộc T14 trở đi).
- Dòng 69: 5. **Kịch bản 5 — Xóa kết quả cũ khi sửa input & Kiểm tra màn hình nhỏ (Responsive):**
- Dòng 73: > **Lưu ý về phương pháp kiểm thử UI:** Các hành vi tương tác trình duyệt (click/Enter nhảy dòng lỗi, disable nút khi đang gọi API, xóa kết quả cũ khi sửa input, bố cục responsive `390×844`) được xác nhận qua **kiểm thử thủ công trên trình duyệt** kết hợp ảnh minh chứng trong thư mục `evidence/T10/`; các luồng HTML và API backend được kiểm thử tự động bằng Pytest.

#### Thuat toan

Số vị trí có từ khóa: 2.

- Dòng 40: - [`app/routes.py`](../../app/routes.py): Bổ sung API `POST /api/parse`, `POST /api/cnf` (chạy pipeline T04 $\to$ T06 $\to$ T07 $\to$ T08 $\to$ T09), `POST /api/cyk`.
- Dòng 128: - Validate ở client phản hồi tức thì khi thiếu trường bắt buộc (không tốn request mạng), còn validate ở server dùng trực tiếp `parseGrammar` (T02/T03) để đảm bảo quy tắc cú pháp CFG, mã lỗi và vị trí dòng/cột luôn thống nhất 100% với lõi thuật toán.

#### Ma nguon

Số vị trí có từ khóa: 5.

- Dòng 38: ## 3. Các file mã nguồn liên quan
- Dòng 40: - [`app/routes.py`](../../app/routes.py): Bổ sung API `POST /api/parse`, `POST /api/cnf` (chạy pipeline T04 $\to$ T06 $\to$ T07 $\to$ T08 $\to$ T09), `POST /api/cyk`.
- Dòng 43: - [`app/static/js/app.js`](../../app/static/js/app.js): Logic nạp ví dụ, đồng bộ số dòng, chèn ký hiệu, validate client, gọi `fetch` API, click-to-focus dòng lỗi và render kết quả.
- Dòng 44: - [`tests/test_input_ui.py`](../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.
- Dòng 79: | STT | Hàm kiểm thử (`tests/test_input_ui.py`) | Nội dung kiểm tra | Kết quả |

#### Kiem thu

Số vị trí có từ khóa: 23.

- Dòng 44: - [`tests/test_input_ui.py`](../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.
- Dòng 73: > **Lưu ý về phương pháp kiểm thử UI:** Các hành vi tương tác trình duyệt (click/Enter nhảy dòng lỗi, disable nút khi đang gọi API, xóa kết quả cũ khi sửa input, bố cục responsive `390×844`) được xác nhận qua **kiểm thử thủ công trên trình duyệt** kết hợp ảnh minh chứng trong thư mục `evidence/T10/`; các luồng HTML và API backend được kiểm thử tự động bằng Pytest.
- Dòng 77: ## 5. Kết quả kiểm thử tự động
- Dòng 79: | STT | Hàm kiểm thử (`tests/test_input_ui.py`) | Nội dung kiểm tra | Kết quả |
- Dòng 81: | 1 | `test_home_page_contains_input_panel_elements` | Kiểm tra đầy đủ thành phần Input Panel trong HTML `/` | PASSED |
- Dòng 82: | 2 | `test_api_parse_valid_grammar` | `POST /api/parse` với CFG hợp lệ & tách token chuỗi | PASSED |
- Dòng 83: | 3 | `test_api_parse_multiline_errors_with_line_numbers` | Trả về đúng số dòng, cột, mã lỗi, gợi ý khi có nhiều lỗi | PASSED |
- Dòng 84: | 4 | `test_api_parse_empty_grammar` | Văn phạm rỗng trả về HTTP 400 | PASSED |
- Dòng 85: | 5 | `test_api_parse_operator_grammar_and_unknown_word_token` | Hỗ trợ `+`, `*`, `id` và cảnh báo ký hiệu lạ trong chuỗi | PASSED |
- Dòng 86: | 6 | `test_api_parse_long_input_grammar` | Văn phạm dài 36 biến xử lý ổn định | PASSED |
- Dòng 87: | 7 | `test_api_cnf_converts_general_cfg_and_validates` | `POST /api/cnf` chạy đủ 5 bước và đạt `validateCNF` | PASSED |
- Dòng 88: | 8 | `test_api_cnf_rejects_invalid_grammar` | `POST /api/cnf` báo lỗi đúng dòng khi CFG sai cú pháp | PASSED |

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 95: | 15 | `test_api_internal_error_returns_json` | Ngoại lệ nội bộ luôn trả 500 JSON (`INTERNAL_ERROR`), không trả HTML | PASSED |

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- http://localhost:5000`

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/routes.py`
- `app/static/css/style.css`
- `app/static/js/app.js`
- `app/templates/index.html`
- `tests/test_input_ui.py`

## TV3 - T17-cyk-explanation

Nguồn: [T17-cyk-explanation.md](../contributions/TV3/T17-cyk-explanation.md).

Số dòng: 168.

### Danh sách đề mục

- Dòng 1: T17 - Mô Hình Dữ Liệu Giải Thích CYK & Thống Kê Độ Phức Tạp
- Dòng 3: 1. Thông tin task
- Dòng 18: 2. Mục tiêu
- Dòng 27: 3. Thiết kế Module & API Contract (Bàn giao cho TV4 — T19)
- Dòng 29: 3.1. Các file mã nguồn liên quan
- Dòng 36: 3.2. Cấu trúc JSON trả về từ `POST /api/cyk` (Contract cho T19)
- Dòng 97: 3.3. Bảng mã nguyên nhân Rejected (`CYKRejectionReason.code`)
- Dòng 111: 4. Công thức thống kê độ phức tạp
- Dòng 122: 5. Kết quả kiểm thử tự động
- Dòng 148: Ảnh minh chứng kiểm thử
- Dòng 161: 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 18.

- Dòng 9: | Hạng mục | Thuật toán / API Contract |
- Dòng 10: | Hàm & Lớp chính | `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity`, `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason` |
- Dòng 14: | Phạm vi | Chỉ xây dựng explanation model, complexity stats và API contract JSON; **không render parse tree hoặc panel UI** |
- Dòng 20: 1. Xây dựng mô hình dữ liệu giải thích CYK (`CYKExplanation`) từ ô đích $T[0, n]$, bảng quy hoạch động (`CYKTable`), tập backpointer (`CYKTraceEntry`) và các lỗi đầu vào (nếu có).
- Dòng 22: 3. Với kết quả **Rejected**: phân loại chính xác nguyên nhân không thể sinh tiếp (`EMPTY_STRING_NOT_ACCEPTED`, `UNKNOWN_TERMINAL`, `NO_TERMINAL_PRODUCER`, `EMPTY_BASE_CELL`, `NO_VALID_COMBINATION`, `START_SYMBOL_MISSING`, `INPUT_ERROR`).
- Dòng 23: 4. Trả về đầy đủ thống kê độ phức tạp (`n`, `production_count`, `table_cells`, `non_empty_cells`, `split_evaluations`, `combination_checks`, `trace_entries_count`, `estimated_operations`, `theoretical_time`, `theoretical_space`) qua module contract và `POST /api/cyk`.
- Dòng 27: ## 3. Thiết kế Module & API Contract (Bàn giao cho TV4 — T19)
- Dòng 31: - [`app/algorithms/cyk/explanation.py`](../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- Dòng 34: - [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.
- Dòng 36: ### 3.2. Cấu trúc JSON trả về từ `POST /api/cyk` (Contract cho T19)
- Dòng 94: Khi có lỗi đầu vào (HTTP `400`):
- Dòng 95: - Trả `success: false`, `errors: [...]`, kèm `explanation` có `rejection_reasons[0].code == "INPUT_ERROR"` để T19 luôn xử lý thống nhất theo một schema duy nhất.

#### Thuat toan

Số vị trí có từ khóa: 1.

- Dòng 9: | Hạng mục | Thuật toán / API Contract |

#### Ma nguon

Số vị trí có từ khóa: 9.

- Dòng 29: ### 3.1. Các file mã nguồn liên quan
- Dòng 31: - [`app/algorithms/cyk/explanation.py`](../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- Dòng 32: - [`app/algorithms/cyk/__init__.py`](../../app/algorithms/cyk/__init__.py): Export toàn bộ hàm & dataclass của T17.
- Dòng 33: - [`app/routes.py`](../../app/routes.py): Nối `run_cyk` (T14) + `explain_cyk` (T17) vào `POST /api/cyk`, trả thêm các trường `cyk`, `explanation`, `complexity`, `accepted`, `membership`.
- Dòng 34: - [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.
- Dòng 95: - Trả `success: false`, `errors: [...]`, kèm `explanation` có `rejection_reasons[0].code == "INPUT_ERROR"` để T19 luôn xử lý thống nhất theo một schema duy nhất.
- Dòng 97: ### 3.3. Bảng mã nguyên nhân Rejected (`CYKRejectionReason.code`)
- Dòng 99: | Mã lỗi (`code`) | Ý nghĩa |
- Dòng 124: Bộ kiểm thử được đặt tại [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py):

#### Kiem thu

Số vị trí có từ khóa: 18.

- Dòng 34: - [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.
- Dòng 122: ## 5. Kết quả kiểm thử tự động
- Dòng 124: Bộ kiểm thử được đặt tại [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py):
- Dòng 126: | STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
- Dòng 128: | 1 | `test_explain_cyk_short_string_accepted_and_rejected` | Chuỗi ngắn $n=1$ (Accepted & Rejected thiếu start symbol) | PASSED |
- Dòng 129: | 2 | `test_explain_cyk_empty_string_accepted_and_rejected` | Chuỗi rỗng `ε` ($n=0$) có và không có $S \to \varepsilon$ | PASSED |
- Dòng 130: | 3 | `test_explain_cyk_classic_accepted_key_splits_and_complexity` | Chuỗi `baaba` ($n=5$): kiểm tra `primary_splits` và `complexity` | PASSED |
- Dòng 131: | 4 | `test_explain_cyk_long_string_complexity_formulas` | Chuỗi dài $n=12$: kiểm chứng công thức số ô, split, phép kết hợp | PASSED |
- Dòng 132: | 5 | `test_explain_cyk_ambiguous_grammar_detection` | Grammar mơ hồ `S -> S S \| a` với `aaa`: `is_ambiguous=True`, `total_derivation_count=2` | PASSED |
- Dòng 133: | 6 | `test_explain_cyk_ambiguity_only_in_child_subtree` | Mơ hồ chỉ nằm ở nhánh con (`root_derivation_count=1`, `total_derivation_count=2`) | PASSED |
- Dòng 134: | 7 | `test_explain_cyk_unknown_terminal_and_no_producer` | Terminal lạ ngoài $\Sigma$ và token không có luật sinh | PASSED |
- Dòng 135: | 8 | `test_explain_cyk_rejected_no_valid_combination` | Hàng cơ sở đầy đủ nhưng ô đích rỗng (`NO_VALID_COMBINATION`) | PASSED |

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 10.

- Dòng 1: # T17 - Mô Hình Dữ Liệu Giải Thích CYK & Thống Kê Độ Phức Tạp
- Dòng 10: | Hàm & Lớp chính | `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity`, `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason` |
- Dòng 14: | Phạm vi | Chỉ xây dựng explanation model, complexity stats và API contract JSON; **không render parse tree hoặc panel UI** |
- Dòng 23: 4. Trả về đầy đủ thống kê độ phức tạp (`n`, `production_count`, `table_cells`, `non_empty_cells`, `split_evaluations`, `combination_checks`, `trace_entries_count`, `estimated_operations`, `theoretical_time`, `theoretical_space`) qua module contract và `POST /api/cyk`.
- Dòng 31: - [`app/algorithms/cyk/explanation.py`](../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- Dòng 33: - [`app/routes.py`](../../app/routes.py): Nối `run_cyk` (T14) + `explain_cyk` (T17) vào `POST /api/cyk`, trả thêm các trường `cyk`, `explanation`, `complexity`, `accepted`, `membership`.
- Dòng 111: ## 4. Công thức thống kê độ phức tạp
- Dòng 118: - **Ước lượng độ phức tạp lý thuyết:** Thời gian $O(n^3 \cdot |P|)$ (`estimated_operations` $= n^3 \cdot |P|$, bằng $0$ khi $n = 0$), bộ nhớ $O(n^2 \cdot |V|)$.
- Dòng 130: | 3 | `test_explain_cyk_classic_accepted_key_splits_and_complexity` | Chuỗi `baaba` ($n=5$): kiểm tra `primary_splits` và `complexity` | PASSED |
- Dòng 131: | 4 | `test_explain_cyk_long_string_complexity_formulas` | Chuỗi dài $n=12$: kiểm chứng công thức số ô, split, phép kết hợp | PASSED |

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cyk/__init__.py`
- `app/algorithms/cyk/explanation.py`
- `app/routes.py`
- `tests/test_cyk_explanation.py`

## TV3 - T23-thuc-nghiem

Nguồn: [T23-thuc-nghiem.md](../contributions/TV3/T23-thuc-nghiem.md).

Số dòng: 210.

### Danh sách đề mục

- Dòng 1: T23 - Thực Nghiệm Đo Số Luật, Thời Gian, Bộ Nhớ, Đối Chứng JFLAP & Tổng Hợp Kiểm Thử
- Dòng 3: 1. Thông tin task
- Dòng 17: 2. Cấu hình môi trường & Phương pháp đo
- Dòng 37: 3. Thực nghiệm 1: Chuyển đổi CFG $\to$ CNF (Số luật, Thời gian, Bộ nhớ)
- Dòng 39: 3.1. Bảng số liệu đo trên 6 văn phạm đại diện
- Dòng 52: 3.2. Nhận xét về chuyển đổi CNF
- Dòng 59: 4. Thực nghiệm 2: Hiệu năng CYK theo độ dài chuỗi $n$ & So sánh lý thuyết
- Dòng 61: 4.1. Bảng số liệu CYK chi tiết
- Dòng 63: A. Văn phạm không mơ hồ `a^k b^k` CNF (`5` luật, Accepted)
- Dòng 76: B. Biểu thức số học CNF (`22` luật, Accepted)
- Dòng 88: C. Văn phạm mơ hồ dày `S -> S S | a` (`2` luật, Accepted)
- Dòng 101: D. Chuỗi bị từ chối do sai cấu trúc `a^(k+1) b^(k-1)` (`5` luật, Rejected)
- Dòng 112: 4.2. Biểu đồ thời gian và đỉnh bộ nhớ
- Dòng 118: 4.3. Đối chiếu tỷ lệ tăng trưởng thực nghiệm với độ phức tạp lý thuyết $O(n^3)$
- Dòng 129: 5. Phân tích Bottleneck, Giới hạn & Rủi ro Input Lớn
- Dòng 144: 6. Đối chứng JFLAP 7.1 trên 2 CFG đại diện
- Dòng 146: 6.1. CFG 1 — `S -> a S b | a b` (File JFLAP: `docs/contributions/TV1/evidence/T15/jflap/t15-source.jff`)
- Dòng 166: 6.2. CFG 2 — CYK kinh điển (`S -> AB | BC; A -> BA | a; B -> CC | b; C -> AB | a`, File JFLAP: `docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff`)
- Dòng 188: 7. Tổng hợp dữ liệu kiểm thử từ các task kiểm thử (T05, T09, T15, T16, T21, T22)
- Dòng 203: 8. Kết luận & Bàn giao cho T24
- Dòng 209: Ảnh minh chứng chạy thực nghiệm

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 2.

- Dòng 129: ## 5. Phân tích Bottleneck, Giới hạn & Rủi ro Input Lớn
- Dòng 196: | **Pipeline CFG $\to$ CNF & Idempotence** | `T15` (`TV1`) | `28` test tích hợp (`test_cnf_pipeline_integration.py`), chạy lặp lần 2 trên output CNF + kiểm tra mọi chuỗi $\{a,b\}$ độ dài `0..6` | **28/28 PASS (100%)** |

#### Thuat toan

Số vị trí có từ khóa: 1.

- Dòng 196: | **Pipeline CFG $\to$ CNF & Idempotence** | `T15` (`TV1`) | `28` test tích hợp (`test_cnf_pipeline_integration.py`), chạy lặp lần 2 trên output CNF + kiểm tra mọi chuỗi $\{a,b\}$ độ dài `0..6` | **28/28 PASS (100%)** |

#### Ma nguon

Số vị trí có từ khóa: 12.

- Dòng 11: | Script tái lập | [`scripts/benchmark_t23.py`](../../scripts/benchmark_t23.py) |
- Dòng 133: - Nguyên nhân trực tiếp tại `app/algorithms/cyk/core.py` (dòng 126): `if entry not in entries: entries.append(entry)` thực hiện tìm kiếm tuyến tính $O(\ell)$ trên danh sách `list` cho mỗi ô có tối đa $\ell - 1$ điểm chia, làm chi phí khử trùng lý thuyết trên grammar mơ hồ dày có thể lên đến $O(n^4)$ và bộ nhớ lưu trace đạt $O(n^3)$ thay vì $O(n^2)$.
- Dòng 139: - Với grammar mơ hồ, giao diện chỉ hiển thị **1 cây phân tích cú pháp đại diện** (kèm thông báo tổng số cây dẫn xuất bị chặn trần ở `1.000` trong `explanation.py` để tránh tràn số Catalan).
- Dòng 184: - **Kết luận đối chứng JFLAP:** Ứng dụng khớp **20/20** kết quả tham chiếu được kiểm tra trên 2 tệp grammar JFLAP (`t15-source.jff`, `t16-cyk-classic.jff`), khớp cấu trúc CNF đẳng cấu 1–1 với ảnh/kết quả JFLAP 7.1 của T15 và mọi chuỗi `Accepted` đều dựng được Parse Tree có `terminal_yield()` trùng khít chuỗi gốc; ngoài ra, **3/3** trường hợp của T21 đã được chạy xác thực trực tiếp bằng JFLAP 7.1 ở chế độ headless. *(Lưu ý: `scripts/benchmark_t23.py` kiểm tra tự động 20 chuỗi theo bảng tham chiếu đã ghi sẵn, không trực tiếp gọi `JFLAP.jar` trong lúc chạy benchmark).*
- Dòng 190: > **Phân biệt nguồn số liệu:** Các số liệu benchmark CNF/CYK (Mục 3–4) được đo trực tiếp bằng `scripts/benchmark_t23.py` trên máy thực nghiệm; các số liệu kiểm thử membership CFG vs CNF, idempotence, validator và test runner dưới đây được **tổng hợp nguyên trạng** từ báo cáo bàn giao của các task kiểm thử (T05, T09, T15, T16, T21, T22), không yêu cầu các thành viên chạy lại.
- Dòng 194: | **Parser & Khử $\varepsilon$** | `T05` (`TV2`) | `80` test (`test_parser_epsilon.py`) + `52` test (`test_remove_epsilon.py`) | **100% PASS** |
- Dòng 195: | **CNF Validator (9 mã vi phạm Hopcroft)** | `T09` (`TV2`) | `53` test (`test_validate_cnf.py`) | **53/53 PASS (100%)** |
- Dòng 196: | **Pipeline CFG $\to$ CNF & Idempotence** | `T15` (`TV1`) | `28` test tích hợp (`test_cnf_pipeline_integration.py`), chạy lặp lần 2 trên output CNF + kiểm tra mọi chuỗi $\{a,b\}$ độ dài `0..6` | **28/28 PASS (100%)** |
- Dòng 205: - **Nguồn số liệu rõ ràng:** Các số liệu benchmark CNF/CYK (Mục 3–4) được tạo trực tiếp bởi `scripts/benchmark_t23.py`; số liệu kiểm thử membership, idempotence, validator và runner (Mục 7) được tổng hợp từ các task kiểm thử T05–T22; phần đối chứng JFLAP gồm 20 chuỗi tham chiếu trên 2 tệp `.jff` kết hợp với 3 chuỗi đã chạy JFLAP 7.1 headless ở T21.
- Dòng 206: - Đã hoàn tất đầy đủ 7 mục checklist của T23 kèm bộ kiểm thử tự động cho chính script thực nghiệm tại [`tests/test_t23_benchmark.py`](../../tests/test_t23_benchmark.py).
- Dòng 207: - Toàn bộ dữ liệu gốc (`.json`, `.csv`), biểu đồ (`.svg`) và script tái lập (`scripts/benchmark_t23.py`) đã được lưu trữ đầy đủ để **T24** kiểm tra minh chứng cá nhân của 5 thành viên và đưa vào báo cáo cuối kỳ.
- Dòng 210: ![Chạy script thực nghiệm benchmark_t23.py](../contributions/TV3/evidence/T23/04-benchmark-run.png)

#### Kiem thu

Số vị trí có từ khóa: 7.

- Dòng 1: # T23 - Thực Nghiệm Đo Số Luật, Thời Gian, Bộ Nhớ, Đối Chứng JFLAP & Tổng Hợp Kiểm Thử
- Dòng 188: ## 7. Tổng hợp dữ liệu kiểm thử từ các task kiểm thử (T05, T09, T15, T16, T21, T22)
- Dòng 190: > **Phân biệt nguồn số liệu:** Các số liệu benchmark CNF/CYK (Mục 3–4) được đo trực tiếp bằng `scripts/benchmark_t23.py` trên máy thực nghiệm; các số liệu kiểm thử membership CFG vs CNF, idempotence, validator và test runner dưới đây được **tổng hợp nguyên trạng** từ báo cáo bàn giao của các task kiểm thử (T05, T09, T15, T16, T21, T22), không yêu cầu các thành viên chạy lại.
- Dòng 192: | Hạng mục kiểm chứng | Nguồn dữ liệu | Quy mô kiểm thử | Kết quả tổng hợp |
- Dòng 199: | **Unified Test Runner & Determinism** | `T22` (`TV5`) | `25` ca test matrix + `5` ca determinism/immutability + `25` ca runner (`repeat=3`, clean venv) | **871/871 Python + 26/26 JS PASS (100%)** |
- Dòng 205: - **Nguồn số liệu rõ ràng:** Các số liệu benchmark CNF/CYK (Mục 3–4) được tạo trực tiếp bởi `scripts/benchmark_t23.py`; số liệu kiểm thử membership, idempotence, validator và runner (Mục 7) được tổng hợp từ các task kiểm thử T05–T22; phần đối chứng JFLAP gồm 20 chuỗi tham chiếu trên 2 tệp `.jff` kết hợp với 3 chuỗi đã chạy JFLAP 7.1 headless ở T21.
- Dòng 206: - Đã hoàn tất đầy đủ 7 mục checklist của T23 kèm bộ kiểm thử tự động cho chính script thực nghiệm tại [`tests/test_t23_benchmark.py`](../../tests/test_t23_benchmark.py).

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 14.

- Dòng 1: # T23 - Thực Nghiệm Đo Số Luật, Thời Gian, Bộ Nhớ, Đối Chứng JFLAP & Tổng Hợp Kiểm Thử
- Dòng 32: | Đo đỉnh bộ nhớ | `tracemalloc.get_traced_memory()` — chỉ đo đỉnh cấp phát bộ nhớ đối tượng Python trong khối đo (đơn vị `KB`), không phải tổng RAM của tiến trình OS hay container |
- Dòng 37: ## 3. Thực nghiệm 1: Chuyển đổi CFG $\to$ CNF (Số luật, Thời gian, Bộ nhớ)
- Dòng 41: | Mã | Văn phạm CFG | `\|V\|` trước $\to$ sau | `\|P\|` trước $\to$ sau | Hệ số phình luật | Start sau CNF | Đạt `validateCNF` | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
- Dòng 53: - Tất cả 6/6 văn phạm đều chuyển đổi trong dưới `0.70 ms`, đỉnh cấp phát bộ nhớ Python theo `tracemalloc` `< 72 KB` và vượt qua 100% `validateCNF`.
- Dòng 65: | $n$ | Số ô DP $\frac{n(n+1)}{2}$ | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
- Dòng 78: | $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
- Dòng 90: | $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
- Dòng 103: | $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
- Dòng 112: ### 4.2. Biểu đồ thời gian và đỉnh bộ nhớ
- Dòng 116: ![Đỉnh bộ nhớ CYK theo độ dài chuỗi n](../contributions/TV3/evidence/T23/03-cyk-memory-vs-n.svg)
- Dòng 118: ### 4.3. Đối chiếu tỷ lệ tăng trưởng thực nghiệm với độ phức tạp lý thuyết $O(n^3)$

#### Trich dan

Số vị trí có từ khóa: 2.

- Dòng 44: | `G2` | `S -> a S b \| ε` (Hopcroft `S0`) | `1 → 6` | `2 → 9` | `×4.50` | `S0` | Có | `0.3123` | `29.09` |
- Dòng 195: | **CNF Validator (9 mã vi phạm Hopcroft)** | `T09` (`TV2`) | `53` test (`test_validate_cnf.py`) | **53/53 PASS (100%)** |

### Nguồn tham khảo được nhắc đến

- Dòng 44: | `G2` | `S -> a S b \| ε` (Hopcroft `S0`) | `1 → 6` | `2 → 9` | `×4.50` | `S0` | Có | `0.3123` | `29.09` |
- Dòng 195: | **CNF Validator (9 mã vi phạm Hopcroft)** | `T09` (`TV2`) | `53` test (`test_validate_cnf.py`) | **53/53 PASS (100%)** |

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến

- `.json`
- `app/algorithms/cyk/core.py`
- `docs/contributions/TV4/evidence/T21/jflap/verification.json`
- `evidence/T23/t23_raw_data.json`
- `explanation.py`
- `scripts/benchmark_t23.py`
- `test_cnf_pipeline_integration.py`
- `test_parser_epsilon.py`
- `test_remove_epsilon.py`
- `test_validate_cnf.py`
- `tests/test_t23_benchmark.py`

## TV4 - T18-backpointer

Nguồn: [T18-backpointer.md](../contributions/TV4/T18-backpointer.md).

Số dòng: 509.

### Danh sách đề mục

- Dòng 1: T18 — Backpointer và dựng parse tree
- Dòng 3: 1. Thông tin nhiệm vụ
- Dòng 14: 2. Các file thực hiện
- Dòng 25: 3. Dữ liệu đầu vào và backpointer
- Dòng 57: 4. Quy ước chỉ số theo slide
- Dòng 82: 5. Cấu trúc cây
- Dòng 110: 6. Thuật toán buildParseTree
- Dòng 136: Pseudocode dựng cây theo đoạn [i, j]
- Dòng 171: 7. Xử lý grammar mơ hồ
- Dòng 184: 8. Xử lý dữ liệu không hợp lệ
- Dòng 202: 9. Kiểm thử
- Dòng 281: 10. Phân tích bộ nhớ và thời gian
- Dòng 290: Cây đầu ra
- Dòng 304: Bảng CYK và backpointer
- Dòng 315: Chi phí của cách triển khai hiện tại
- Dòng 332: 11. Phạm vi và bàn giao
- Dòng 348: 12. Hình ảnh minh chứng
- Dòng 350: Thuật toán và cấu trúc cây — 24 ca đạt
- Dòng 354: Metadata, tích hợp và API — 22 ca đạt
- Dòng 358: Tổng hợp hai file — 46 ca đạt
- Dòng 362: Toàn bộ dự án — 737 ca đạt
- Dòng 366: Coverage module dựng cây — 100%
- Dòng 373: 13. Nội dung chuẩn bị bảo vệ
- Dòng 375: Backpointer dùng để làm gì?
- Dòng 386: Dựng cây như thế nào?
- Dòng 399: Quy đổi chỉ số theo slide
- Dòng 417: Xử lý grammar mơ hồ
- Dòng 427: Độ phức tạp
- Dòng 444: 14. Dữ liệu bàn giao cho T19
- Dòng 464: 15. Kiểm tra coverage
- Dòng 488: 16. Tài liệu tham khảo và sử dụng AI
- Dòng 498: 17. PR và CI

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 19.

- Dòng 8: - Đầu ra: `buildParseTree`.
- Dòng 25: ## 3. Dữ liệu đầu vào và backpointer
- Dòng 33: - `table.tokens`: các token đầu vào.
- Dòng 113: `buildParseTree` là alias phục vụ tên đầu ra trong bảng phân công.
- Dòng 117: 1. Kiểm tra đầu vào thuộc kiểu `CYKResult`.
- Dòng 129: 10. Kiểm tra chuỗi lá của cây khớp các token đầu vào.
- Dòng 182: Hàm không liệt kê tất cả cây và không thay đổi kết quả CYK đầu vào.
- Dòng 186: - Đầu vào sai kiểu: phát sinh `TypeError`.
- Dòng 196: phải khớp token đầu vào. Trace terminal có `token=None` bị từ chối.
- Dòng 200: - Chuỗi lá cuối cùng phải khớp token đầu vào.
- Dòng 224: | Không thay đổi đầu vào | Dựng và sửa cây không làm thay đổi CYKResult |
- Dòng 232: | Đầu ra | Alias, xuất qua package và dữ liệu JSON |

#### Thuat toan

Số vị trí có từ khóa: 14.

- Dòng 9: - Mục tiêu: dựng một cây dẫn xuất từ kết quả và backpointer của thuật toán CYK.
- Dòng 18: | `app/algorithms/cyk/parse_tree.py` | Cấu trúc nút và thuật toán dựng cây |
- Dòng 21: | `tests/test_parse_tree_t19.py` | Metadata, terminal nhiều ký tự, pipeline và API cho T19 |
- Dòng 27: Hàm nhận một đối tượng `CYKResult` do thuật toán CYK hiện có trả về.
- Dòng 110: ## 6. Thuật toán buildParseTree
- Dòng 136: ### Pseudocode dựng cây theo đoạn [i, j]
- Dòng 209: | `tests/test_parse_tree_t19.py` | 22 | Metadata, pipeline và API phục vụ T19 |
- Dòng 229: | Tích hợp pipeline | CFG → CNF → CYK → cây cho chuỗi `abc`, `aabc` |
- Dòng 240: Test thuật toán và cấu trúc cây:
- Dòng 312: Đây là dữ liệu đã được thuật toán CYK tạo trước khi dựng cây.
- Dòng 345: - Bộ kiểm thử cấu trúc cây, metadata, pipeline và API.
- Dòng 346: - Phân tích bộ nhớ, pseudocode, báo cáo coverage và ảnh minh chứng.

#### Ma nguon

Số vị trí có từ khóa: 9.

- Dòng 18: | `app/algorithms/cyk/parse_tree.py` | Cấu trúc nút và thuật toán dựng cây |
- Dòng 19: | `app/algorithms/cyk/__init__.py` | Xuất các thành phần T18 qua package CYK |
- Dòng 20: | `tests/test_parse_tree.py` | Kiểm thử cấu trúc cây và các trường hợp đặc biệt |
- Dòng 21: | `tests/test_parse_tree_t19.py` | Metadata, terminal nhiều ký tự, pipeline và API cho T19 |
- Dòng 22: | `app/routes.py` | Trả `parse_tree` qua API CYK |
- Dòng 136: ### Pseudocode dựng cây theo đoạn [i, j]
- Dòng 208: | `tests/test_parse_tree.py` | 24 | Cấu trúc cây, dữ liệu lỗi và nhánh bảo vệ cuối |
- Dòng 209: | `tests/test_parse_tree_t19.py` | 22 | Metadata, pipeline và API phục vụ T19 |
- Dòng 346: - Phân tích bộ nhớ, pseudocode, báo cáo coverage và ảnh minh chứng.

#### Kiem thu

Số vị trí có từ khóa: 28.

- Dòng 12: tích hợp API và kiểm thử tại máy; CI của bản sửa được xác nhận riêng sau khi push.
- Dòng 20: | `tests/test_parse_tree.py` | Kiểm thử cấu trúc cây và các trường hợp đặc biệt |
- Dòng 202: ## 9. Kiểm thử
- Dòng 204: Hai file kiểm thử:
- Dòng 212: Các nhóm trường hợp đã kiểm thử:
- Dòng 246: Kết quả: **24 passed**.
- Dòng 254: Kết quả: **22 passed**.
- Dòng 262: Kết quả: **46 passed**. Có thể đổi `-q` thành `-v` để xem từng ca test.
- Dòng 272: Kiểm thử toàn bộ dự án:
- Dòng 278: Kết quả: **737 passed**. Thời gian chạy có thể khác nhau giữa các lần;
- Dòng 345: - Bộ kiểm thử cấu trúc cây, metadata, pipeline và API.
- Dòng 346: - Phân tích bộ nhớ, pseudocode, báo cáo coverage và ảnh minh chứng.

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 9.

- Dòng 281: ## 10. Phân tích bộ nhớ và thời gian
- Dòng 298: Tổng số nút là `3n - 1`, nên bộ nhớ cây đầu ra là `O(n)`.
- Dòng 306: Bảng biến CYK có giới hạn bộ nhớ `O(n² × |V|)`.
- Dòng 328: Vì vậy, `O(n)` là giới hạn bộ nhớ của cây đầu ra;
- Dòng 330: backpointer và dữ liệu tạm, chỉ dùng `O(n)` bộ nhớ.
- Dòng 346: - Phân tích bộ nhớ, pseudocode, báo cáo coverage và ảnh minh chứng.
- Dòng 427: ### Độ phức tạp
- Dòng 431: - Cây CNF có 3n - 1 nút, nên bộ nhớ cây đầu ra là O(n).
- Dòng 439: Bảng biến dùng tối đa O(n² × |V|) bộ nhớ;

#### Trich dan

Số vị trí có từ khóa: 1.

- Dòng 488: ## 16. Tài liệu tham khảo và sử dụng AI

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/actions/runs/48734162077
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/34

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/algorithms/cyk/__init__.py`
- `app/algorithms/cyk/parse_tree.py`
- `app/routes.py`
- `tests/test_parse_tree.py`
- `tests/test_parse_tree_t19.py`

## TV4 - T19-parse-tree-ui

Nguồn: [T19-parse-tree-ui.md](../contributions/TV4/T19-parse-tree-ui.md).

Số dòng: 638.

### Danh sách đề mục

- Dòng 1: T19 — Render parse tree và giải thích Accepted/Rejected
- Dòng 3: 1. Thông tin nhiệm vụ
- Dòng 20: 2. Đối chiếu yêu cầu nhiệm vụ
- Dòng 34: 3. Các file bàn giao
- Dòng 66: 4. Contract dữ liệu và quy đổi chỉ số
- Dòng 68: 4.1. Dữ liệu từ API
- Dòng 89: 4.2. Metadata trên node T18
- Dòng 108: 4.3. Quy đổi theo slide
- Dòng 134: 5. Layout và tương tác
- Dòng 136: 5.1. Chuyển dữ liệu thành scene
- Dòng 148: 5.2. Bố trí cây
- Dòng 161: 5.3. Chọn node và inspector
- Dòng 185: 5.4. Cây sâu/rộng và khả năng đọc
- Dòng 196: 5.5. Chi phí xử lý giao diện
- Dòng 214: 6. Trạng thái và quản lý request
- Dòng 233: 7. Pseudocode
- Dòng 279: 8. Kiểm thử tự động
- Dòng 285: 8.1. Lệnh kiểm tra
- Dòng 298: 8.2. Kết quả thực tế
- Dòng 314: 8.3. Phạm vi 20 ca pytest
- Dòng 329: 8.4. Phạm vi 6 ca Node.js
- Dòng 338: 8.5. Giới hạn của kết quả kiểm thử
- Dòng 348: 9. Demo và kiểm thử trực tiếp trên trình duyệt
- Dòng 350: 9.1. Chạy ứng dụng
- Dòng 366: 9.2. Các trường hợp đã có ảnh thực tế
- Dòng 378: 9.3.  Kết quả kiểm thử trực tiếp trên trình duyệt
- Dòng 390: 10. Ảnh minh chứng và mục đích sử dụng
- Dòng 409: 10.1. Tổng hợp các bộ ảnh
- Dòng 423: 10.2. Minh chứng kiểm thử tự động
- Dòng 443: 10.3. Grammar mơ hồ — Accepted, cây và backpointer
- Dòng 477: 10.4. Grammar có epsilon — Chuỗi rỗng được chấp nhận
- Dòng 503: 10.5. Grammar có epsilon — Chuỗi aab bị từ chối
- Dòng 534: 10.6. Cây sâu — Chuỗi 20 token và chọn node bên trong
- Dòng 576: 10.7. Phạm vi sử dụng minh chứng
- Dòng 589: 11. Nội dung chuẩn bị bảo vệ
- Dòng 591: T19 lấy kết luận ở đâu?
- Dòng 597: Vì sao cây có S0 hoặc biến trung gian?
- Dòng 603: Node liên kết backpointer như thế nào?
- Dòng 609: Vì sao aaaa có cả số 3 và số 5?
- Dòng 617: Vì sao cần AbortController và requestVersion?
- Dòng 623: Bộ test chứng minh những gì?
- Dòng 631: 12. Tài liệu tham khảo

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 2.

- Dòng 636: - Sipser, M. (2013). *Introduction to the Theory of Computation*
- Dòng 638: [Thông tin từ nhà xuất bản](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790).

#### Input / Output

Số vị trí có từ khóa: 28.

- Dòng 9: | Đầu ra | Parse tree UI + explanation view |
- Dòng 11: | Dữ liệu đầu vào | Parse tree T18, trace CYK và explanation/complexity T17 |
- Dòng 26: | Hiển thị Accepted/Rejected từ dữ liệu backend | Dùng `membership`, `accepted`, `summary`, `rejection_reasons` | Test contract và ảnh kết luận/lý do |
- Dòng 27: | Xử lý cây sâu/rộng, mơ hồ, reset và đổi input | Duyệt lặp, cuộn, zoom, cảnh báo; reset và loại phản hồi cũ | Test cây 200 token; ảnh cây 20 token và grammar mơ hồ; các thao tác đã được test ở mục 9 |
- Dòng 45: | `tests/test_parse_tree_ui.py` | Kiểm thử template, tài nguyên, contract API và gọi bộ test Node.js |
- Dòng 66: ## 4. Contract dữ liệu và quy đổi chỉ số
- Dòng 227: `AbortController` hủy việc chờ request phía trình duyệt khi đầu vào thay đổi.
- Dòng 229: `requestVersion` được kiểm tra sau các bước bất đồng bộ, ngăn phản hồi cũ hiển thị trở lại sau khi input đã đổi hoặc reset.
- Dòng 323: | Input không hợp lệ | 3 | Sai grammar, thiếu chuỗi và start không hợp lệ |
- Dòng 331: 1. Đọc metadata/trace trực tiếp và không thay đổi input.
- Dòng 368: | Ca demo | Đầu vào | Kết quả quan sát |
- Dòng 383: | Sửa input | Lần lượt sửa grammar, ký hiệu bắt đầu và chuỗi sau khi có kết quả; cây, inspector và explanation cũ được dọn, trở về trạng thái chờ | Đạt |

#### Thuat toan

Số vị trí có từ khóa: 3.

- Dòng 64: Các chức năng CFG/CNF của những thành viên khác tiếp tục sử dụng luồng xử lý hiện có.
- Dòng 233: ## 7. Pseudocode
- Dòng 581: - Dùng ảnh CFG/CNF làm bối cảnh pipeline và tư liệu bổ sung khi bảo vệ.

#### Ma nguon

Số vị trí có từ khóa: 19.

- Dòng 13: | Kiểm thử tại máy | 20 test pytest T19 đạt, 6 test Node.js đạt, 757 test pytest toàn dự án đạt |
- Dòng 28: | Bàn giao UI, ảnh demo, kiểm thử và Markdown | Các file ở mục 3, ảnh ở mục 10 | Có mã nguồn, test, tài liệu và ảnh thực tế |
- Dòng 40: | `app/static/js/parse-tree.js` | Chuyển cây thành scene, layout SVG, explanation, inspector, zoom và reset |
- Dòng 43: | `app/static/js/app.js` | Tích hợp view với luồng CYK, dọn kết quả và loại phản hồi lỗi thời |
- Dòng 44: | `app/routes.py` | Bổ sung cây null trong phản hồi lỗi CYK và thống nhất schema lỗi nội bộ |
- Dòng 45: | `tests/test_parse_tree_ui.py` | Kiểm thử template, tài nguyên, contract API và gọi bộ test Node.js |
- Dòng 50: Trong HTML, `parse-tree.js` được nạp trước `app.js`, cả hai sử dụng `defer`.
- Dòng 233: ## 7. Pseudocode
- Dòng 283: Kết quả đã chạy trên code nhánh T19 tại máy ngày 11/12/2026.
- Dòng 302: | Cú pháp `parse-tree.js` | Đạt, không báo lỗi |
- Dòng 303: | Cú pháp `app.js` | Đạt, không báo lỗi |
- Dòng 304: | `tests/test_parse_tree_ui.py` | **20 passed**, không skip |

#### Kiem thu

Số vị trí có từ khóa: 32.

- Dòng 13: | Kiểm thử tại máy | 20 test pytest T19 đạt, 6 test Node.js đạt, 757 test pytest toàn dự án đạt |
- Dòng 14: | Trạng thái | Đã triển khai chức năng, có kiểm thử tự động và ảnh demo; Các thao tác tại mục 9.3 đã được kiểm tra trực tiếp trên Chrome và đạt trong các trường hợp đã thử.|
- Dòng 24: | Nhận parse tree T18 và explanation T17 | Đọc `parse_tree`, `cyk.trace`, `explanation`, `complexity` từ API | Kiểm thử API cho Accepted, Rejected, epsilon, mơ hồ và lỗi |
- Dòng 28: | Bàn giao UI, ảnh demo, kiểm thử và Markdown | Các file ở mục 3, ảnh ở mục 10 | Có mã nguồn, test, tài liệu và ảnh thực tế |
- Dòng 45: | `tests/test_parse_tree_ui.py` | Kiểm thử template, tài nguyên, contract API và gọi bộ test Node.js |
- Dòng 46: | `tests/test_parse_tree_view.cjs` | Kiểm thử metadata, trace và layout bằng JavaScript |
- Dòng 48: | `docs/contributions/TV4/evidence/T19/` | Ảnh giao diện và kết quả kiểm thử |
- Dòng 279: ## 8. Kiểm thử tự động
- Dòng 304: | `tests/test_parse_tree_ui.py` | **20 passed**, không skip |
- Dòng 306: | Toàn bộ pytest | **757 passed**, không skip |
- Dòng 308: Một test pytest gọi bộ 6 test Node.js. Không cộng thành 26 test pytest riêng của T19.
- Dòng 314: ### 8.3. Phạm vi 20 ca pytest

#### Edge case

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Do phuc tap

Số vị trí có từ khóa: 8.

- Dòng 11: | Dữ liệu đầu vào | Parse tree T18, trace CYK và explanation/complexity T17 |
- Dòng 24: | Nhận parse tree T18 và explanation T17 | Đọc `parse_tree`, `cyk.trace`, `explanation`, `complexity` từ API | Kiểm thử API cho Accepted, Rejected, epsilon, mơ hồ và lỗi |
- Dòng 80: | `complexity` | T17 | Thống kê và độ phức tạp |
- Dòng 207: - Bộ nhớ phụ trợ: `O(N + E + B)`.
- Dòng 459: | [ảnh 3.png](<../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%203.png>) | Các split 1, 2, 3; hai đoạn nguồn và bảng thống kê | Minh chứng phần luật/điểm chia và complexity được trình bày trên giao diện |
- Dòng 492: | [ảnh 2.png](<../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%202.png>) | Accepted, ký hiệu bắt đầu CNF S0, một cây và thống kê n = 0 | Minh chứng explanation và complexity cho trường hợp chuỗi rỗng |
- Dòng 551: | [ảnh 2.png](<../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%202.png>) | Accepted, n = 20, một cây và bảng complexity | Minh chứng explanation và thống kê cho chuỗi dài hơn các ví dụ nhỏ |
- Dòng 635: - Mã nguồn T17 trong repository: explanation model/API và complexity được cung cấp qua `POST /api/cyk`.

#### Trich dan

Số vị trí có từ khóa: 3.

- Dòng 631: ## 12. Tài liệu tham khảo
- Dòng 636: - Sipser, M. (2013). *Introduction to the Theory of Computation*
- Dòng 638: [Thông tin từ nhà xuất bản](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790).

### Nguồn tham khảo được nhắc đến

- Dòng 636: - Sipser, M. (2013). *Introduction to the Theory of Computation*
- Dòng 638: [Thông tin từ nhà xuất bản](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790).

### URL được ghi nhận

- https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app.js`
- `app/routes.py`
- `app/static/css/style.css`
- `app/static/js/app.js`
- `app/static/js/parse-tree.js`
- `app/templates/index.html`
- `parse-tree.js`
- `tests/test_parse_tree_ui.py`
- `tests/test_parse_tree_view.cjs`

## TV4 - T20-cyk-table-ui

Nguồn: [T20-cyk-table-ui.md](../contributions/TV4/T20-cyk-table-ui.md).

Số dòng: 454.

### Danh sách đề mục

- Dòng 1: T20 — Bảng CYK, chọn ô và chạy từng bước
- Dòng 13: 1. Mục tiêu và kết quả thực hiện
- Dòng 27: 2. Các file triển khai
- Dòng 41: 3. Dữ liệu đầu vào và quy ước chỉ số
- Dòng 71: Giới hạn của dữ liệu truy vết
- Dòng 79: 4. Trạng thái và điều khiển từng bước
- Dòng 116: 5. Bố cục, bảng lớn và vòng đời kết quả
- Dòng 137: 6. Chạy giao diện
- Dòng 149: 7. Các ca giao diện đã thực hiện và chụp minh chứng
- Dòng 151: 7.1. Ví dụ 1 — Văn phạm đơn giản, chuỗi ab
- Dòng 173: 7.2. Ví dụ 2 — CYK kinh điển, chuỗi baaba
- Dòng 196: 7.3. Ví dụ 3 — Văn phạm mơ hồ, chuỗi aaaa
- Dòng 216: 7.4. Ví dụ 4 — Terminal lạ và ô rỗng, chuỗi ax
- Dòng 238: 7.5. Ví dụ 5 — Chuỗi rỗng epsilon
- Dòng 258: 7.6. Ví dụ 6 — Chuỗi aaab, 4 token
- Dòng 288: 7.7. Kiểm tra nút Reset bước
- Dòng 304: 7.8. Kiểm tra bảng lớn 20 token
- Dòng 334: 8. Kiểm thử tự động và ảnh kết quả
- Dòng 336: 8.1. Lệnh chạy
- Dòng 353: 8.2. Kết quả đối chiếu trực tiếp từ ảnh
- Dòng 375: 8.3. Phạm vi kiểm thử
- Dòng 398: 9. Tổng hợp những nội dung đã thực hiện
- Dòng 418: 10. Danh mục ảnh và mục đích sử dụng
- Dòng 442: 11. Bàn giao và giới hạn
- Dòng 448: 12. Tài liệu đối chiếu trong dự án

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 10.

- Dòng 34: | `app/static/js/app.js` | Render dữ liệu CYK và dọn kết quả khi input/yêu cầu thay đổi |
- Dòng 41: ## 3. Dữ liệu đầu vào và quy ước chỉ số
- Dòng 108: | Reset bước | Đưa bảng về bước 0, giữ input và cây T19 |
- Dòng 379: - Không thay đổi input hoặc dùng chung mảng mutable.
- Dòng 424: | 1 | `test UI/example 1- don gian.png` | Dữ liệu đầu vào ca ab |
- Dòng 426: | 3 | `test UI/example 2 cyk kinh dien.png` | Dữ liệu đầu vào ca baaba |
- Dòng 428: | 5 | `test UI/example 3-van-pham-mo-ho.png` | Dữ liệu đầu vào văn phạm mơ hồ |
- Dòng 430: | 7 | `test UI/example 4 chuoi bi tu choi.png` | Dữ liệu đầu vào chuỗi ax |
- Dòng 432: | 9 | `test UI/example 5 chuoi epsilon.png` | Dữ liệu đầu vào chuỗi epsilon |
- Dòng 434: | 11 | `test UI/example 6 4-token.png` | Dữ liệu đầu vào chuỗi aaab, 4 token |

#### Thuat toan

Số vị trí có từ khóa: 1.

- Dòng 39: Không thay đổi thuật toán CYK hoặc mã nguồn dựng cây T18/T19. Script T20 được nạp trước `app.js`; phiên bản cache của tài nguyên T20 và `app.js` là `20`.

#### Ma nguon

Số vị trí có từ khóa: 5.

- Dòng 31: | `app/static/js/cyk-table.js` | Mô hình trình diễn, tiến/lùi/reset, bảng và inspector |
- Dòng 34: | `app/static/js/app.js` | Render dữ liệu CYK và dọn kết quả khi input/yêu cầu thay đổi |
- Dòng 36: | `tests/test_cyk_table_ui.py` | Template, assets, hợp đồng API và replay dữ liệu thật bằng Node |
- Dòng 39: Không thay đổi thuật toán CYK hoặc mã nguồn dựng cây T18/T19. Script T20 được nạp trước `app.js`; phiên bản cache của tài nguyên T20 và `app.js` là `20`.
- Dòng 451: - `app/routes.py`: hợp đồng phản hồi của `/api/cyk`.

#### Kiem thu

Số vị trí có từ khóa: 19.

- Dòng 11: | Bộ ảnh hiện tại | 12 ảnh của 6 ví dụ, 2 ảnh kiểm tra Reset bước/bảng lớn và 3 ảnh kiểm thử tự động; tổng cộng 17 ảnh |
- Dòng 25: | Bàn giao dữ liệu thật, ảnh, kiểm thử và Markdown | Tích hợp API hiện có, hai file test, 17 ảnh và tài liệu này | Mục 7–10 |
- Dòng 35: | `tests/test_cyk_table_view.cjs` | Kiểm thử mô hình JavaScript |
- Dòng 334: ## 8. Kiểm thử tự động và ảnh kết quả
- Dòng 357: | Node | 12 tests, 12 pass, 0 fail, 0 skipped | `15-t20-node-tests-12-passed.png` |
- Dòng 358: | Pytest T20 | 15 passed trong 0.69s | `16-t20-ui-tests-15-passed.png` |
- Dòng 359: | Toàn bộ pytest | 772 passed trong 2.12s | `17-all-tests-772-passed.png` |
- Dòng 365: ![12 test Node đều đạt](../contributions/TV4/evidence/T20/15-t20-node-tests-12-passed.png)
- Dòng 369: ![15 test T20 đều đạt](../contributions/TV4/evidence/T20/16-t20-ui-tests-15-passed.png)
- Dòng 373: ![Toàn bộ dự án có 772 test đạt](../contributions/TV4/evidence/T20/17-all-tests-772-passed.png)
- Dòng 375: ### 8.3. Phạm vi kiểm thử
- Dòng 392: 15 test pytest T20 gồm kiểm tra template, hai assets, 11 ca API và một test tích hợp gọi Node với dữ liệu API thật. Các ca API bao gồm ví dụ tối thiểu, kinh điển, biểu thức, epsilon được chấp nhận/từ chối, mơ hồ, chuỗi 20 token, terminal lạ, ô gốc rỗng, start `S0` và một token.

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 454: - Bảng phân công T20: bảng tam giác, chọn ô, từng bước, xử lý trường hợp biên và bàn giao minh chứng.

#### Do phuc tap

Số vị trí có từ khóa: 1.

- Dòng 122: Mô hình không tạo sẵn một đối tượng cho mọi bước bậc ba và không sao chép toàn bảng cho từng bước. Mỗi ô lưu khoảng số bước; `stepAt()` tìm ô bằng tìm kiếm nhị phân rồi xác định split. Gọi `B` là số backpointer được giữ, bộ nhớ mô hình là `O(n^2 + B)`, ngoài JSON gốc; DOM có `n(n+1)/2` nút ô. Chi phí render còn phụ thuộc số biến và số entry trong inspector.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- http://127.0.0.1:5000`

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app.js`
- `app/routes.py`
- `app/static/css/cyk-table.css`
- `app/static/js/app.js`
- `app/static/js/cyk-table.js`
- `app/templates/index.html`
- `tests/test_cyk_table_ui.py`
- `tests/test_cyk_table_view.cjs`

## TV4 - T21-tich-hop-docker

Nguồn: [T21-tich-hop-docker.md](../contributions/TV4/T21-tich-hop-docker.md).

Số dòng: 243.

### Danh sách đề mục

- Dòng 1: T21A — Tích hợp ứng dụng, xử lý lỗi và chuẩn bị demo
- Dòng 14: 1. Yêu cầu và kết quả
- Dòng 25: 2. Hiện trạng trước khi sửa
- Dòng 31: 3. Luồng dữ liệu sau tích hợp
- Dòng 43: 4. Các sửa đổi chính
- Dòng 45: 4.1. API
- Dòng 64: 4.2. Giới hạn trình diễn web
- Dòng 79: 4.3. Frontend
- Dòng 89: 5. Source và tài liệu bàn giao
- Dòng 103: 6. Kiểm thử
- Dòng 154: 7. Đối chứng JFLAP
- Dòng 181: 8. Demo và bản dự phòng
- Dòng 198: 9. Minh chứng
- Dòng 220: 10. Hướng dẫn và checklist tiếp nhận cho TV1

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 11.

- Dòng 19: | Chuẩn hóa dữ liệu và xử lý lỗi | JSON sai kiểu trả 400; đầu vào vượt ngân sách trả 413; lỗi nội bộ trả JSON 500 và ghi log server; trình duyệt có timeout và phục hồi trạng thái |
- Dòng 47: `APIInputError` phân biệt lỗi yêu cầu với lỗi chương trình. `_extract_payload()` yêu cầu JSON object, grammar/word là string, start_symbol là string hoặc null. Chuỗi rỗng hoặc grammar sai vẫn được báo theo parser/kiểm tra nghiệp vụ hiện có.
- Dòng 52: | Trường dữ liệu sai kiểu | 400 / INVALID_INPUT_TYPE | Sai kiểu dữ liệu |
- Dòng 70: | Số luật CNF | Tối đa 2.000 luật ở đầu vào chuyển đổi và các bước trung gian được kiểm tra |
- Dòng 77: Giới hạn đặt ở route web, không thay đổi các hàm thuật toán dùng trực tiếp trong Python. Hủy fetch ở trình duyệt không tự dừng phép tính server; ngân sách đầu vào là lớp kiểm tra riêng. Đây chưa phải cơ chế hard timeout cho tiến trình server hoặc hàng đợi tác vụ.
- Dòng 82: - Timeout phân biệt với hủy do sửa input/reset; hủy chủ động không hiện lỗi timeout.
- Dòng 86: - Nhãn HTTP 500, 413 và lỗi đầu vào được phân biệt; mã kỹ thuật có nhãn tiếng Việt.
- Dòng 150: | Phản hồi trễ 4 giây rồi đổi input | Kết quả cũ không xuất hiện lại; bảng/cây vẫn ẩn |
- Dòng 158: - **Trên cửa sổ JFLAP 7.1:** mở file grammar, chọn Input → Multiple Brute Force Parse, nhập aabb và aab, bấm Run Inputs. Kết quả lần lượt là Accept và Reject, đã lưu ảnh thực tế.
- Dòng 183: Ba ca chính và thời lượng nằm trong [kịch bản demo](../contributions/TV4/T21A-demo-script.md). Ngôn ngữ demo là `a^n b^n`, n >= 0. Accepted và Rejected là kết quả membership; lỗi grammar là lỗi đầu vào, được trình bày riêng.
- Dòng 196: Nếu server hoặc công cụ trình diễn gặp sự cố, mở các ảnh theo thứ tự để tiếp tục giải thích đầu vào, kết quả và cách xử lý lỗi. Nêu rõ đây là ảnh kết quả đã chạy trước đó. Phần đối chứng JFLAP dùng [ảnh GUI hai ca](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png), [bản ghi verification.json](../contributions/TV4/evidence/T21/jflap/verification.json) và [file grammar jff](../contributions/TV4/evidence/T21/jflap/t21-anbn.jff).

#### Thuat toan

Số vị trí có từ khóa: 5.

- Dòng 36: 4. Với chuyển CNF/CYK: kiểm tra ngân sách tổ hợp epsilon và chạy pipeline loại epsilon → unit → vô ích → thay terminal → nhị phân hóa.
- Dòng 77: Giới hạn đặt ở route web, không thay đổi các hàm thuật toán dùng trực tiếp trong Python. Hủy fetch ở trình duyệt không tự dừng phép tính server; ngân sách đầu vào là lớp kiểm tra riêng. Đây chưa phải cơ chế hard timeout cho tiến trình server hoặc hàng đợi tác vụ.
- Dòng 98: | `scripts/VerifyT21Jflap.java` | Gọi parser của JFLAP.jar; không cài lại thuật toán |
- Dòng 135: Các test mới bao phủ JSON sai kiểu/định dạng, kiểu trường, dữ liệu xuyên pipeline, chuỗi demo liên tiếp, giới hạn token/tổ hợp/số luật/công việc, chặn CYK khi validator fail và log ngoại lệ. Bộ Node dùng VM, DOM/HTTP giả lập để kiểm tra timeout/race của hàm submitAction thật; không thay thế kiểm tra trình duyệt.
- Dòng 215: | [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) | 44 test tích hợp T21A đạt, gồm hợp đồng API, pipeline, giới hạn xử lý và kiểm tra bộ Node |

#### Ma nguon

Số vị trí có từ khóa: 10.

- Dòng 87: - Tăng phiên bản cache app.js thành `21a2`.
- Dòng 93: | `app/routes.py` | Kiểm tra payload, ngân sách, validator gate và log lỗi |
- Dòng 94: | `app/static/js/app.js` | Timeout, phục hồi và chống phản hồi cũ |
- Dòng 95: | `app/templates/index.html` | Phiên bản cache app.js |
- Dòng 96: | `tests/test_t21_integration.py` | 44 test T21A, gồm một test gọi Node |
- Dòng 97: | `tests/test_app_requests.cjs` | 8 test orchestration của app.js thật trong VM |
- Dòng 99: | `scripts/verify_t21_jflap.py` | So sánh JFLAP/API và lưu kết quả có hash |
- Dòng 100: | `README.md` | Hướng dẫn chạy/test và trạng thái mã nguồn hiện tại |
- Dòng 230: Mở `http://127.0.0.1:5000`; dừng server cũ và Ctrl+F5 nếu cần. `PORT` và `FLASK_DEBUG` đọc từ biến môi trường; run.py không tự nạp file .env. Ví dụ PowerShell đổi cổng: `$env:PORT = "5001"`.
- Dòng 241: Lưu ý cho T21B: job test phải có Node.js vì test T21A không cho bỏ qua Node. Dockerfile hiện có chạy ứng dụng Python và healthcheck; không cần đưa JFLAP/JDK vào image chạy web. Quyết định đóng gói và smoke test runtime do TV1 tiếp tục xử lý.

#### Kiem thu

Số vị trí có từ khóa: 14.

- Dòng 27: Baseline đã có parser, 5 bước CNF, validator, CYK, giải thích, bảng từng bước và cây. Kiểm tra baseline có 772 test pytest và 18 test Node đạt.
- Dòng 103: ## 6. Kiểm thử
- Dòng 121: | Phạm vi kiểm thử | Kết quả thực tế | Minh chứng |
- Dòng 123: | Điều khiển request của giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) |
- Dòng 124: | Tích hợp T21A | 44 test pytest đạt trong 1,02 giây | [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) |
- Dòng 125: | Toàn bộ bộ kiểm thử Python của dự án | 816 test pytest đạt trong 2,36 giây | [13-all-tests-816-passed.png](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png) |
- Dòng 127: 44 test T21A nằm trong tổng 816 test pytest. Trong 44 test T21A có một test gọi bộ 8 test Node; không cộng các nhóm này thành tổng test độc lập. Lần kiểm tra gộp ba bộ Node của T19/T20/T21A trước đó đạt 26 test; ảnh 11 chỉ minh chứng riêng 8 test Node T21A. Thời gian trên là số đo của lần chạy trong ảnh, có thể khác khi chạy lại. Node là yêu cầu kiểm tra T21A: thiếu Node sẽ báo lỗi thay vì bỏ qua kiểm thử.
- Dòng 129: ![T21A — 8 test Node đạt, không có test thất bại hoặc bị bỏ qua](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png)
- Dòng 131: ![T21A — 44 test tích hợp pytest đạt](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png)
- Dòng 133: ![Toàn bộ dự án — 816 test pytest đạt](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png)
- Dòng 200: Thư mục có 13 ảnh: 9 ảnh giao diện ứng dụng, 1 ảnh đối chứng JFLAP và 3 ảnh kết quả kiểm thử. File grammar `.jff` và bản ghi `verification.json` được lưu riêng trong thư mục `jflap/`.
- Dòng 214: | [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) | 8 test Node T21A đạt: lỗi kết nối, JSON, timeout, hủy request, phản hồi cũ và phục hồi giao diện |

#### Edge case

Số vị trí có từ khóa: 3.

- Dòng 58: | Ngoại lệ nội bộ; chi tiết stack chỉ ghi log server | 500 / INTERNAL_ERROR | Lỗi máy chủ |
- Dòng 135: Các test mới bao phủ JSON sai kiểu/định dạng, kiểu trường, dữ liệu xuyên pipeline, chuỗi demo liên tiếp, giới hạn token/tổ hợp/số luật/công việc, chặn CYK khi validator fail và log ngoại lệ. Bộ Node dùng VM, DOM/HTTP giả lập để kiểm tra timeout/race của hàm submitAction thật; không thay thế kiểm tra trình duyệt.
- Dòng 152: Trì hoãn/HTML lỗi và route chụp ảnh chỉ được thêm tạm trong tiến trình thử, không có trong source ứng dụng. Khi thử grammar sai/413, console có thể ghi HTTP 400/413 đúng như thiết kế; không xem đó là ngoại lệ JavaScript chưa xử lý.

#### Do phuc tap

Số vị trí có từ khóa: 1.

- Dòng 62: Lỗi `/api/cyk` tiếp tục có explanation, complexity và parse_tree null theo hợp đồng T19. Không trả stack trace hoặc dữ liệu chẩn đoán nội bộ ra giao diện.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- http://127.0.0.1:5000`

### Tệp mã nguồn và dữ liệu được nhắc đến

- `app/routes.py`
- `app/static/js/app.js`
- `app/templates/index.html`
- `scripts/verify_t21_jflap.py`
- `tests/test_app_requests.cjs`
- `tests/test_t21_integration.py`
- `verification.json`

## TV4 - T21A-demo-script

Nguồn: [T21A-demo-script.md](../contributions/TV4/T21A-demo-script.md).

Số dòng: 73.

### Danh sách đề mục

- Dòng 1: T21A — Kịch bản demo 9 phút
- Dòng 9: 1. Thời lượng và thao tác
- Dòng 22: 2. Lời dẫn gợi ý
- Dòng 36: 3. Đối chứng JFLAP khi trình bày
- Dòng 49: 4. Phương án dự phòng
- Dòng 63: 5. Minh chứng kiểm thử khi được hỏi

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Input / Output

Số vị trí có từ khóa: 2.

- Dòng 13: | 0:00–1:00 | Giới thiệu giao diện và dữ liệu | Đầu vào là CFG, start và chuỗi; đầu ra có CNF, bảng, giải thích và cây |
- Dòng 38: Mở [t21-anbn.jff](../contributions/TV4/evidence/T21/jflap/t21-anbn.jff), chọn Input → Multiple Brute Force Parse, nhập `aabb` và `aab`, rồi bấm Run Inputs. Chỉ hai ca này được trình diễn trên cửa sổ JFLAP:

#### Thuat toan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Ma nguon

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Kiem thu

Số vị trí có từ khóa: 7.

- Dòng 20: | 7:30–9:00 | Nêu tích hợp, lỗi, giới hạn và kết quả test; tổng kết | Có timeout/giới hạn xử lý; 8 test Node T21A, 44 test tích hợp và toàn bộ 816 test pytest đạt; source và hướng dẫn đã chuẩn bị để TV1 kiểm tra tiếp |
- Dòng 34: **Kết:** “Phần kiểm thử đã đạt 8 test Node cho điều khiển request, 44 test tích hợp T21A và toàn bộ 816 test pytest của dự án. T21A tập trung bảo đảm luồng end-to-end ổn định và có thể trình diễn. Phần bàn giao ghi rõ cách chạy, test và các giới hạn để TV1 tiếp nhận thực hiện T21B.”
- Dòng 63: ## 5. Minh chứng kiểm thử khi được hỏi
- Dòng 69: | Xử lý request và phục hồi giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) |
- Dòng 70: | Tích hợp T21A | 44 test pytest đạt | [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) |
- Dòng 71: | Kiểm thử toàn dự án | 816 test pytest đạt | [13-all-tests-816-passed.png](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png) |
- Dòng 73: 44 test T21A thuộc tổng 816 test pytest; một test T21A gọi bộ 8 test Node. Khi trả lời, nêu từng phạm vi và không cộng ba số thành tổng test độc lập. Bộ Node kiểm tra mã JavaScript với DOM/HTTP giả lập; các ảnh giao diện và thao tác demo minh chứng phần hiển thị thực tế. Đây là kết quả chạy trên máy cục bộ; việc TV1 tiếp nhận source và kết quả Docker/CI được xác nhận riêng trong [tài liệu bàn giao T21A](../contributions/TV4/T21-tich-hop-docker.md).

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 61: Không dùng chuỗi dài làm phần demo chính. Với bảng lớn, dùng Xem toàn bộ thay vì bấm qua hàng nghìn bước. Có thể dùng `ε` hoặc `S -> SS | a` với `aaaa` khi cần trả lời thêm về trường hợp biên/mơ hồ.

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận

- http://127.0.0.1:5000`

### Tệp mã nguồn và dữ liệu được nhắc đến


## TV5 - T02-cfg-parser

Nguồn: [T02-cfg-parser.md](../contributions/TV5/T02-cfg-parser.md).

Số dòng: 545.

### Danh sách đề mục

- Dòng 1: T02 - Parser CFG và Tokenizer
- Dòng 3: 1. Thông tin task
- Dòng 15: 2. Mục tiêu
- Dòng 27: 3. Cơ sở lý thuyết - R02
- Dòng 29: 3.1. Định nghĩa CFG
- Dòng 49: 3.2. Ví dụ văn phạm
- Dòng 72: 3.3. Quy ước nhập văn phạm
- Dòng 88: 4. Mô hình dữ liệu Grammar
- Dòng 119: 4.1. Các phương thức
- Dòng 133: 5. Thiết kế Tokenizer - R04
- Dòng 135: 5.1. Đầu vào
- Dòng 139: 5.2. Đầu ra
- Dòng 152: 5.3. Các loại token
- Dòng 163: 5.4. Thuật toán
- Dòng 173: 5.5. Ví dụ
- Dòng 196: 6. Thiết kế Parser CFG - R04
- Dòng 198: 6.1. Hàm chính
- Dòng 211: 6.2. Kết quả trả về
- Dòng 219: 6.3. Luồng xử lý
- Dòng 243: 6.4. Các bước thuật toán
- Dòng 262: 7. Xử lý lỗi
- Dòng 288: 8. Ví dụ Input và Output
- Dòng 290: 8.1. Văn phạm hợp lệ
- Dòng 321: 8.2. Văn phạm không hợp lệ
- Dòng 341: 9. Phân tích độ phức tạp
- Dòng 364: 10. Cấu trúc mã nguồn
- Dòng 376: 11. Kiểm thử
- Dòng 378: 11.1. Môi trường
- Dòng 386: 11.2. Chạy riêng test T02
- Dòng 398: 11.3. Chạy toàn bộ test dự án
- Dòng 410: 11.4. Tổng hợp kết quả
- Dòng 421: 11.5. Các trường hợp kiểm thử chính
- Dòng 444: 11.6. Docker và CI
- Dòng 452: 12. Lỗi gặp phải và cách xử lý
- Dòng 454: 12.1. Lỗi dây chuyền khi kiểm tra start symbol
- Dòng 483: 13. Hạn chế hiện tại
- Dòng 495: 14. Hướng phát triển
- Dòng 503: 15. Nội dung cần nắm khi bảo vệ
- Dòng 519: 16. Minh chứng
- Dòng 531: 17. Khai báo sử dụng AI
- Dòng 537: 18. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 5.

- Dòng 27: ## 3. Cơ sở lý thuyết - R02
- Dòng 29: ### 3.1. Định nghĩa CFG
- Dòng 31: Văn phạm phi ngữ cảnh (Context-Free Grammar) được định nghĩa:
- Dòng 505: 1. Định nghĩa CFG và bốn thành phần V, Σ, P, S.
- Dòng 535: Mã nguồn đã được kiểm thử local bởi thành viên thực hiện. Thành viên cần nắm được nguyên lý hoạt động và chịu trách nhiệm kiểm tra nội dung trước khi bàn giao.

#### Input / Output

Số vị trí có từ khóa: 12.

- Dòng 24: - Cung cấp dữ liệu đầu vào cho các module CNF và CYK.
- Dòng 135: ### 5.1. Đầu vào
- Dòng 139: ### 5.2. Đầu ra
- Dòng 175: Đầu vào:
- Dòng 245: 1. Kiểm tra dữ liệu đầu vào rỗng hoặc sai kiểu.
- Dòng 288: ## 8. Ví dụ Input và Output
- Dòng 292: Input:
- Dòng 300: Output khi gọi Grammar.to_dict():
- Dòng 323: Input:
- Dòng 329: Output:
- Dòng 345: - n là tổng số ký tự đầu vào.
- Dòng 442: | Đầu vào sai kiểu | PASS |

#### Thuat toan

Số vị trí có từ khóa: 8.

- Dòng 9: | Nhóm công việc | Thuật toán cốt lõi |
- Dòng 129: Phương thức copy hỗ trợ các thuật toán chuyển đổi CFG sang CNF mà không làm thay đổi văn phạm ban đầu.
- Dòng 163: ### 5.4. Thuật toán
- Dòng 219: ### 6.3. Luồng xử lý
- Dòng 243: ### 6.4. Các bước thuật toán
- Dòng 374: T02 không thay đổi Flask skeleton hoặc các module thuật toán khác.
- Dòng 533: Sử dụng ChatGPT để hỗ trợ thiết kế cấu trúc dữ liệu, xây dựng thuật toán, đề xuất unit test, phân tích lỗi và soạn thảo tài liệu kỹ thuật.
- Dòng 545: Các module đã tạo là nền tảng để tiếp tục T03, chuyển đổi CFG sang CNF và tích hợp thuật toán CYK.

#### Ma nguon

Số vị trí có từ khóa: 11.

- Dòng 79: | Mũi tên | ASCII hoặc Unicode | ->, → |
- Dòng 90: Mô hình Grammar được cài đặt bằng dataclass trong Python.
- Dòng 364: ## 10. Cấu trúc mã nguồn
- Dòng 368: | app/models/grammar.py | Mô hình dữ liệu Grammar |
- Dòng 369: | app/services/tokenizer.py | Phân tách token |
- Dòng 370: | app/services/parser.py | Phân tích cú pháp CFG |
- Dòng 371: | tests/test_parser.py | Unit test T02 |
- Dòng 383: - IDE: Visual Studio Code.
- Dòng 438: | Mũi tên Unicode | PASS |
- Dòng 521: - [ ] Ảnh cây thư mục mã nguồn T02.
- Dòng 535: Mã nguồn đã được kiểm thử local bởi thành viên thực hiện. Thành viên cần nắm được nguyên lý hoạt động và chịu trách nhiệm kiểm tra nội dung trước khi bàn giao.

#### Kiem thu

Số vị trí có từ khóa: 16.

- Dòng 25: - Kiểm thử tự động bằng Pytest.
- Dòng 376: ## 11. Kiểm thử
- Dòng 382: - Pytest: 9.2.0.
- Dòng 412: | Nhóm kiểm thử | Tổng | PASS | FAIL |
- Dòng 421: ### 11.5. Các trường hợp kiểm thử chính
- Dòng 446: - Docker local: chưa kiểm thử.
- Dòng 456: Trong quá trình kiểm thử ban đầu, hai trường hợp:
- Dòng 522: - [ ] Ảnh kiểm thử Grammar Model.
- Dòng 523: - [ ] Ảnh kiểm thử Tokenizer.
- Dòng 524: - [ ] Ảnh kiểm thử Parser CFG.
- Dòng 525: - [ ] Ảnh kết quả 46 passed của T02.
- Dòng 526: - [ ] Ảnh kết quả 50 passed của toàn dự án.

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 483: ## 13. Hạn chế hiện tại

#### Do phuc tap

Số vị trí có từ khóa: 4.

- Dòng 341: ## 9. Phân tích độ phức tạp
- Dòng 349: Tokenizer có độ phức tạp thời gian O(n).
- Dòng 360: - Bộ nhớ: O(n + t + e).
- Dòng 516: 12. Độ phức tạp của tokenizer và parser.

#### Trich dan

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

### Nguồn tham khảo được nhắc đến

Chưa tìm thấy thông tin nguồn qua bộ từ khóa.

### URL được ghi nhận


### Tệp mã nguồn và dữ liệu được nhắc đến


## TV5 - T03-parser-errors

Nguồn: [T03-parser-errors.md](../contributions/TV5/T03-parser-errors.md).

Số dòng: 897.

### Danh sách đề mục

- Dòng 1: T03 - Chuẩn hóa Parser và Diagnostics CFG
- Dòng 3: 1. Thông tin nhiệm vụ
- Dòng 17: 2. Mục tiêu
- Dòng 33: 3. Phạm vi và yêu cầu nhiệm vụ
- Dòng 45: 4. Cơ sở lý thuyết
- Dòng 47: 4.1. Văn phạm phi ngữ cảnh
- Dòng 66: 4.2. Chuẩn hóa đầu vào
- Dòng 88: 4.3. Diagnostics
- Dòng 103: 5. Kiến trúc chương trình
- Dòng 105: 5.1. Luồng xử lý
- Dòng 120: 5.2. Các module
- Dòng 133: 6. Xây dựng Normalizer
- Dòng 135: 6.1. Quy tắc chuẩn hóa
- Dòng 156: 6.2. Cấu trúc NormalizedLine
- Dòng 167: 6.3. Các hàm chính
- Dòng 176: 6.4. Thuật toán chuẩn hóa
- Dòng 197: 6.5. Ánh xạ vị trí cột
- Dòng 235: 6.6. Tính nhất quán
- Dòng 243: 7. Xây dựng Diagnostics
- Dòng 245: 7.1. ErrorCode
- Dòng 263: 7.2. Cấu trúc ParseError
- Dòng 276: 7.3. Class Diagnostics
- Dòng 291: 7.4. Ví dụ dữ liệu lỗi
- Dòng 312: 8. Nâng cấp Parser CFG
- Dòng 314: 8.1. Giao diện hàm
- Dòng 325: 8.2. ParseResult
- Dòng 336: 8.3. Thuật toán tổng quát
- Dòng 368: 8.4. Xử lý nhiều lỗi
- Dòng 396: 8.5. Kiểm tra biến chưa khai báo
- Dòng 413: 8.6. Hạn chế lỗi dây chuyền
- Dòng 425: 8.7. Hỗ trợ ký tự xuống dòng
- Dòng 435: 9. Ví dụ kết quả phân tích
- Dòng 437: 9.1. Văn phạm hợp lệ
- Dòng 467: 9.2. Văn phạm không hợp lệ
- Dòng 494: 10. Phân tích độ phức tạp
- Dòng 503: 10.1. Normalizer
- Dòng 512: 10.2. Parser
- Dòng 522: 10.3. Diagnostics
- Dòng 528: 10.4. Tổng hợp
- Dòng 542: 11. Kiểm thử
- Dòng 544: 11.1. Môi trường
- Dòng 555: 11.2. Kiểm thử Normalizer
- Dòng 582: 11.3. Kiểm thử Diagnostics
- Dòng 601: 11.4. Kiểm thử Parser T03
- Dòng 636: 11.5. Tổng hợp kết quả
- Dòng 650: 11.6. Lệnh kiểm thử
- Dòng 670: 12. Các file đóng góp
- Dòng 682: 13. So sánh trước và sau T03
- Dòng 700: 14. Các vấn đề gặp phải
- Dòng 702: 14.1. Sai lệch vị trí cột
- Dòng 712: 14.2. Khác biệt giữa các kiểu xuống dòng
- Dòng 722: 14.3. Lỗi chạy script kiểm thử
- Dòng 738: 14.4. Tương thích với T02
- Dòng 747: 15. Hạn chế
- Dòng 761: 16. Hướng phát triển
- Dòng 770: 17. Nội dung phục vụ bảo vệ đồ án
- Dòng 772: Câu 1. Tại sao cần Normalizer?
- Dòng 776: Câu 2. Tại sao cần column_map?
- Dòng 780: Câu 3. Tại sao cần mã lỗi?
- Dòng 784: Câu 4. Tại sao kiểm tra biến chưa khai báo sau khi đọc toàn bộ CFG?
- Dòng 788: Câu 5. Tại sao epsilon phải đứng riêng?
- Dòng 792: Câu 6. Parser có dừng khi phát hiện lỗi đầu tiên không?
- Dòng 796: Câu 7. T03 có làm thay đổi thuật toán T02 không?
- Dòng 800: Câu 8. Tại sao khi có lỗi lại trả về grammar=None?
- Dòng 804: Câu 9. Làm sao chứng minh T03 không phá vỡ T02?
- Dòng 808: Câu 10. Đóng góp chính của T03 là gì?
- Dòng 812: 18. Checklist bàn giao
- Dòng 836: 19. Minh chứng kiểm thử
- Dòng 851: 20. Tài liệu tham khảo
- Dòng 868: 21. Sử dụng công cụ hỗ trợ AI
- Dòng 881: 22. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 2.

- Dòng 45: ## 4. Cơ sở lý thuyết
- Dòng 411: Đây là quy tắc kiểm tra đầu vào của dự án, không phải điều kiện bắt buộc của mọi định nghĩa CFG tổng quát.

#### Input / Output

Số vị trí có từ khóa: 27.

- Dòng 15: | Đầu ra | Parser normalization, diagnostics, unit test và tài liệu Markdown |
- Dòng 19: T03 nâng cấp Parser CFG đã xây dựng trong T02 nhằm chuẩn hóa văn bản đầu vào, phát hiện lỗi có hệ thống và cung cấp thông báo lỗi rõ ràng cho người sử dụng.
- Dòng 40: | 4 | Kiểm thử định dạng tương đương, Unicode, lỗi liên tiếp và input rất ngắn | Hoàn thành |
- Dòng 66: ### 4.2. Chuẩn hóa đầu vào
- Dòng 126: | normalizer.py | Chuẩn hóa đầu vào và ánh xạ vị trí |
- Dòng 137: | Thành phần | Đầu vào | Kết quả |
- Dòng 199: Ví dụ đầu vào:
- Dòng 251: | 1 | EMPTY_INPUT | Văn phạm rỗng | Nhập ít nhất một luật sinh |
- Dòng 252: | 2 | INVALID_INPUT_TYPE | Sai kiểu đầu vào | Sử dụng dữ liệu dạng chuỗi |
- Dòng 293: Input:
- Dòng 411: Đây là quy tắc kiểm tra đầu vào của dự án, không phải điều kiện bắt buộc của mọi định nghĩa CFG tổng quát.
- Dòng 439: Input:

#### Thuat toan

Số vị trí có từ khóa: 10.

- Dòng 9: | Nhóm công việc | Thuật toán/Parser |
- Dòng 43: T03 không thực hiện các thuật toán chuyển đổi CNF hoặc phân tích CYK.
- Dòng 101: Diagnostics giúp người dùng xác định nguyên nhân lỗi và chỉnh sửa văn phạm trước khi tiếp tục các thuật toán xử lý CFG.
- Dòng 105: ### 5.1. Luồng xử lý
- Dòng 176: ### 6.4. Thuật toán chuẩn hóa
- Dòng 336: ### 8.3. Thuật toán tổng quát
- Dòng 768: - Kiểm thử tích hợp với pipeline chuyển đổi CNF và CYK.
- Dòng 796: ### Câu 7. T03 có làm thay đổi thuật toán T02 không?
- Dòng 802: Để tránh đưa một Grammar chưa hợp lệ vào những thuật toán phía sau như chuyển đổi CNF và CYK.
- Dòng 895: T03 tạo nền tảng cho việc tích hợp parser với các thuật toán chuyển đổi văn phạm và giao diện người dùng.

#### Ma nguon

Số vị trí có từ khóa: 36.

- Dòng 24: - Hỗ trợ các ký hiệu Unicode được quy định.
- Dòng 40: | 4 | Kiểm thử định dạng tương đương, Unicode, lỗi liên tiếp và input rất ngắn | Hoàn thành |
- Dòng 124: | grammar.py | Lưu trữ mô hình Grammar |
- Dòng 125: | tokenizer.py | Phân tách các token |
- Dòng 126: | normalizer.py | Chuẩn hóa đầu vào và ánh xạ vị trí |
- Dòng 127: | diagnostics.py | Quản lý mã lỗi và thông tin lỗi |
- Dòng 128: | parser.py | Điều phối quá trình phân tích CFG |
- Dòng 129: | test_parser_errors.py | Kiểm thử chức năng T03 |
- Dòng 139: | Mũi tên Unicode | → | -> |
- Dòng 141: | Dấu phân cách Unicode | ｜ | Dấu pipe ASCII |
- Dòng 144: | Khoảng trắng Unicode | NBSP | Dấu cách |
- Dòng 233: Nhờ đó, parser không báo sai vị trí lỗi khi ký hiệu Unicode được thay thế bằng nhiều ký tự ASCII.

#### Kiem thu

Số vị trí có từ khóa: 34.

- Dòng 40: | 4 | Kiểm thử định dạng tương đương, Unicode, lỗi liên tiếp và input rất ngắn | Hoàn thành |
- Dòng 129: | test_parser_errors.py | Kiểm thử chức năng T03 |
- Dòng 237: Normalizer được kiểm thử tính idempotence:
- Dòng 241: Chuẩn hóa lại văn bản đã chuẩn hóa không làm thay đổi kết quả trong các trường hợp được kiểm thử.
- Dòng 542: ## 11. Kiểm thử
- Dòng 553: | Framework kiểm thử | Pytest |
- Dòng 555: ### 11.2. Kiểm thử Normalizer
- Dòng 582: ### 11.3. Kiểm thử Diagnostics
- Dòng 601: ### 11.4. Kiểm thử Parser T03
- Dòng 638: | Bộ kiểm thử | Tổng số test | PASS | FAIL |
- Dòng 648: Kết quả PASS được ghi nhận theo xác nhận kiểm thử local của thành viên thực hiện.
- Dòng 650: ### 11.6. Lệnh kiểm thử

#### Edge case

Số vị trí có từ khóa: 7.

- Dòng 165: NormalizedLine sử dụng dataclass với frozen=True nhằm hạn chế thay đổi dữ liệu sau khi khởi tạo.
- Dòng 413: ### 8.6. Hạn chế lỗi dây chuyền
- Dòng 423: Việc kiểm tra ký hiệu bắt đầu được bỏ qua nếu đã có lỗi trước đó nhằm hạn chế thông báo INVALID_START_SYMBOL phát sinh do quá trình phân tích chưa hoàn chỉnh.
- Dòng 632: | PS28 | Hạn chế lỗi dây chuyền start symbol | PASS |
- Dòng 692: | Khoảng trắng Unicode | Hạn chế | Có chuẩn hóa |
- Dòng 747: ## 15. Hạn chế
- Dòng 767: - Bổ sung kiểm thử sinh dữ liệu và trường hợp biên.

#### Do phuc tap

Số vị trí có từ khóa: 8.

- Dòng 494: ## 10. Phân tích độ phức tạp
- Dòng 508: - Bộ nhớ bổ sung: O(n).
- Dòng 510: Bộ nhớ bổ sung dùng để lưu văn bản chuẩn hóa và ánh xạ vị trí cột.
- Dòng 516: Với giả định thao tác tra cứu set và dictionary có độ phức tạp trung bình O(1):
- Dòng 520: - Bộ nhớ lưu Grammar và tham chiếu: O(t).
- Dòng 526: - Bộ nhớ lưu lỗi: O(e), tính theo số bản ghi.
- Dòng 530: Độ phức tạp thời gian ước tính:
- Dòng 534: Độ phức tạp bộ nhớ bổ sung:

#### Trich dan

Số vị trí có từ khóa: 1.

- Dòng 851: ## 20. Tài liệu tham khảo

### Nguồn tham khảo được nhắc đến

- Dòng 853: 1. Python Software Foundation. Python 3.11 Documentation - dataclasses.
- Dòng 856: 2. Python Software Foundation. Python 3.11 Documentation - enum.
- Dòng 859: 3. Python Software Foundation. Python 3.11 Documentation - json.
- Dòng 862: 4. Pytest Documentation.

### URL được ghi nhận

- https://docs.pytest.org/
- https://docs.python.org/3.11/library/dataclasses.html
- https://docs.python.org/3.11/library/enum.html
- https://docs.python.org/3.11/library/json.html

### Tệp mã nguồn và dữ liệu được nhắc đến


## TV5 - T07-remove-useless

Nguồn: [T07-remove-useless.md](../contributions/TV5/T07-remove-useless.md).

Số dòng: 293.

### Danh sách đề mục

- Dòng 1: T07 - Loại bỏ ký hiệu vô ích (Remove Useless Symbols)
- Dòng 3: 1. Thông tin nhiệm vụ
- Dòng 18: 2. Mục tiêu và cơ sở lý thuyết
- Dòng 30: 3. Thiết kế và thuật toán
- Dòng 73: 4. Ví dụ minh họa
- Dòng 101: 5. Tính đúng đắn và độ phức tạp
- Dòng 116: 6. Giao diện và log biến đổi
- Dòng 134: 7. Tích hợp pipeline CNF
- Dòng 159: 8. Kiểm thử
- Dòng 176: 8.1. Kiểm thử tích hợp bổ sung
- Dòng 191: 8.2. Kết quả thực tế và tái lập
- Dòng 207: 9. Minh chứng
- Dòng 235: 10. Các file đóng góp
- Dòng 245: 11. Hạn chế và hướng phát triển
- Dòng 254: 12. Checklist bàn giao
- Dòng 256: Triển khai ban đầu - PR #9
- Dòng 270: Hoàn thiện theo nhận xét của leader
- Dòng 282: 13. Tài liệu tham khảo
- Dòng 291: 14. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 3.

- Dòng 18: ## 2. Mục tiêu và cơ sở lý thuyết
- Dòng 284: 1. Hopcroft, Motwani & Ullman. Introduction to Automata Theory, Languages, and Computation, 3rd Edition.
- Dòng 285: 2. Michael Sipser. Introduction to the Theory of Computation, 3rd Edition.

#### Input / Output

Số vị trí có từ khóa: 7.

- Dòng 12: | Đầu vào | Grammar |
- Dòng 13: | Đầu ra | RemoveUselessResult |
- Dòng 20: T07 thực hiện loại bỏ ký hiệu vô ích trong văn phạm phi ngữ cảnh G = (V, Σ, P, S), cập nhật tập biến V, tập terminal Σ và tập luật sinh P, đồng thời bảo toàn ngôn ngữ L(G) và không thay đổi Grammar đầu vào.
- Dòng 132: Mỗi UselessRuleChange lưu action, lhs, rhs, reason và phase; to_dict() bổ sung trường rule để hiển thị luật sinh. Phase nhận giá trị non_generating hoặc unreachable. Các danh sách được sắp xếp nhằm đảm bảo kết quả và log T07 nhất quán. Grammar kết quả độc lập với Grammar đầu vào.
- Dòng 184: | INT05 | Không mutation Grammar đầu vào và trung gian | PASS |
- Dòng 247: - Thuật toán giả định đầu vào là Grammar có cấu trúc CFG hợp lệ.
- Dòng 293: T07 hoàn thành thuật toán loại ký hiệu vô ích bằng lặp điểm cố định và BFS, bảo toàn ngôn ngữ, không thay đổi Grammar đầu vào và hỗ trợ log phục vụ trực quan hóa. PR #9 đã được approve, CI passed và merge. Sau khi bổ sung kiểm thử tích hợp với T06 theo nhận xét của leader, kết quả local đạt 10/10 test tích hợp, 70/70 test T07 và 331/331 test toàn dự án. Phần bổ sung đang được hoàn thiện để bàn giao qua PR tiếp theo.

#### Thuat toan

Số vị trí có từ khóa: 12.

- Dòng 28: Thuật toán phải loại non-generating trước, sau đó loại unreachable trên văn phạm trung gian. Nếu thực hiện ngược lại, một số biến reachable ban đầu có thể trở thành unreachable sau khi loại các luật chứa biến non-generating.
- Dòng 30: ## 3. Thiết kế và thuật toán
- Dòng 71: Nếu S không generating, ngôn ngữ là tập rỗng. Thuật toán giữ V = {S}, Σ = ∅ và P = ∅ để bảo toàn cấu trúc Grammar. Không thêm S → ε vì L(G) = ∅ khác với L(G) = {ε}.
- Dòng 134: ## 7. Tích hợp pipeline CNF
- Dòng 157: Pipeline đã được kiểm thử theo thứ tự parseGrammar → removeEpsilon → removeUnit → removeUseless. Kết quả trung gian không bị thay đổi ngoài ý muốn, không còn luật đơn vị, loại bỏ ký hiệu vô ích và bảo toàn epsilon của start symbol khi cần.
- Dòng 171: | TestFullCNFPipeline | 10 | 10 | 0 |
- Dòng 180: | INT01 | Pipeline Parser → T04 → T06 → T07 | PASS |
- Dòng 231: ![Pipeline tests](../contributions/TV5/evidence/T07/06-pipeline-tests-10-passed.png)
- Dòng 239: | app/algorithms/cnf/remove_useless.py | Thuật toán và log T07 |
- Dòng 247: - Thuật toán giả định đầu vào là Grammar có cấu trúc CFG hợp lệ.
- Dòng 273: - [x] Bổ sung 10 test tích hợp pipeline.
- Dòng 293: T07 hoàn thành thuật toán loại ký hiệu vô ích bằng lặp điểm cố định và BFS, bảo toàn ngôn ngữ, không thay đổi Grammar đầu vào và hỗ trợ log phục vụ trực quan hóa. PR #9 đã được approve, CI passed và merge. Sau khi bổ sung kiểm thử tích hợp với T06 theo nhận xét của leader, kết quả local đạt 10/10 test tích hợp, 70/70 test T07 và 331/331 test toàn dự án. Phần bổ sung đang được hoàn thiện để bàn giao qua PR tiếp theo.

#### Ma nguon

Số vị trí có từ khóa: 5.

- Dòng 161: Môi trường: Windows, Python 3.11.9, Pytest 9.2.0, VS Code, PowerShell và .venv.
- Dòng 205: Trước khi bổ sung kiểm thử tích hợp, dự án có 321 test PASS. Sau khi bổ sung 10 test mới, toàn dự án đạt 331 test PASS, trong đó có 70 test T07. Tất cả test T07 đều có thể tái lập từ tests/test_remove_useless.py.
- Dòng 239: | app/algorithms/cnf/remove_useless.py | Thuật toán và log T07 |
- Dòng 240: | app/algorithms/cnf/__init__.py | Export module T07 |
- Dòng 241: | tests/test_remove_useless.py | 60 test ban đầu và 10 test tích hợp bổ sung |

#### Kiem thu

Số vị trí có từ khóa: 21.

- Dòng 15: | Trạng thái PR #9 | Approved, CI passed, merged |
- Dòng 157: Pipeline đã được kiểm thử theo thứ tự parseGrammar → removeEpsilon → removeUnit → removeUseless. Kết quả trung gian không bị thay đổi ngoài ý muốn, không còn luật đơn vị, loại bỏ ký hiệu vô ích và bảo toàn epsilon của start symbol khi cần.
- Dòng 159: ## 8. Kiểm thử
- Dòng 161: Môi trường: Windows, Python 3.11.9, Pytest 9.2.0, VS Code, PowerShell và .venv.
- Dòng 176: ### 8.1. Kiểm thử tích hợp bổ sung
- Dòng 178: | Mã | Nội dung kiểm thử | Kết quả |
- Dòng 193: | Bộ kiểm thử | Kết quả | Thời gian |
- Dòng 205: Trước khi bổ sung kiểm thử tích hợp, dự án có 321 test PASS. Sau khi bổ sung 10 test mới, toàn dự án đạt 331 test PASS, trong đó có 70 test T07. Tất cả test T07 đều có thể tái lập từ tests/test_remove_useless.py.
- Dòng 211: ![T07 tests](../contributions/TV5/evidence/T07/01-t07-tests-70-passed.png)
- Dòng 215: ![All tests](../contributions/TV5/evidence/T07/02-all-tests-331-passed.png)
- Dòng 227: ![GitHub Actions](../contributions/TV5/evidence/T07/05-github-actions-passed.png)
- Dòng 231: ![Pipeline tests](../contributions/TV5/evidence/T07/06-pipeline-tests-10-passed.png)

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 245: ## 11. Hạn chế và hướng phát triển

#### Do phuc tap

Số vị trí có từ khóa: 3.

- Dòng 101: ## 5. Tính đúng đắn và độ phức tạp
- Dòng 114: Mỗi vòng generating bổ sung ít nhất một biến hoặc kết thúc nên có tối đa n vòng bổ sung. BFS đưa mỗi biến vào hàng đợi tối đa một lần. Độ phức tạp bộ nhớ bổ sung là O(n+t+p+m). Phân tích giả định tra cứu set/dictionary có chi phí trung bình O(1), chưa tính đầy đủ chi phí sắp xếp phục vụ determinism và sao chép dữ liệu log.
- Dòng 249: - Log lưu ba trạng thái Grammar nên phát sinh chi phí bộ nhớ.

#### Trich dan

Số vị trí có từ khóa: 3.

- Dòng 282: ## 13. Tài liệu tham khảo
- Dòng 284: 1. Hopcroft, Motwani & Ullman. Introduction to Automata Theory, Languages, and Computation, 3rd Edition.
- Dòng 285: 2. Michael Sipser. Introduction to the Theory of Computation, 3rd Edition.

### Nguồn tham khảo được nhắc đến

- Dòng 284: 1. Hopcroft, Motwani & Ullman. Introduction to Automata Theory, Languages, and Computation, 3rd Edition.
- Dòng 285: 2. Michael Sipser. Introduction to the Theory of Computation, 3rd Edition.
- Dòng 288: 5. Pytest Documentation: https://docs.pytest.org/

### URL được ghi nhận

- https://docs.pytest.org/
- https://docs.python.org/3.11/library/collections.html
- https://docs.python.org/3.11/library/dataclasses.html
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/actions/runs/47360147327
- https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/9

### Tệp mã nguồn và dữ liệu được nhắc đến


## TV5 - T22-test-runner

Nguồn: [T22-test-runner.md](../contributions/TV5/T22-test-runner.md).

Số dòng: 699.

### Danh sách đề mục

- Dòng 1: T22 - Test Matrix và Test Runner tổng
- Dòng 3: 1. Thông tin nhiệm vụ
- Dòng 16: 2. Mục tiêu và phạm vi
- Dòng 33: 3. Cấu trúc triển khai
- Dòng 46: 4. Kiến trúc Test Runner
- Dòng 48: 4.1. Luồng thực thi
- Dòng 64: 4.2. Cơ chế thực hiện
- Dòng 74: 4.3. Các hàm chính
- Dòng 93: 4.4. Quy tắc xác định trạng thái
- Dòng 106: 5. Chuẩn hóa dữ liệu kiểm thử
- Dòng 131: 6. Test Matrix
- Dòng 133: 6.1. Parser và Diagnostics
- Dòng 145: 6.2. CNF Pipeline
- Dòng 164: 6.3. CYK và Parse Tree
- Dòng 179: 6.4. API Integration
- Dòng 190: 6.5. Tổng hợp Test Matrix
- Dòng 200: 7. Kiểm thử Determinism và Mutation
- Dòng 202: 7.1. Tính xác định của kết quả
- Dòng 215: 7.2. Kiểm thử giữa các tiến trình
- Dòng 227: 7.3. Kiểm thử Mutation
- Dòng 244: 7.4. Kết quả kiểm thử
- Dòng 260: 8. Kiểm thử chức năng Test Runner
- Dòng 290: 9. Kết quả kiểm thử tổng hợp
- Dòng 292: 9.1. Môi trường thực thi
- Dòng 305: 9.2. Kết quả trước và sau T22
- Dòng 316: 9.3. Kết quả riêng của T22
- Dòng 329: 9.4. Kết quả toàn dự án
- Dòng 359: 10. Kiểm chứng Runner phát hiện lỗi
- Dòng 393: 11. Kiểm thử lặp lại
- Dòng 417: 12. Kiểm thử trên môi trường sạch
- Dòng 446: 13. Hướng dẫn tái lập kiểm thử
- Dòng 448: 13.1. Cài đặt môi trường
- Dòng 460: 13.2. Chạy test riêng T22
- Dòng 472: 13.3. Chạy Test Runner tổng
- Dòng 478: 13.4. Các tham số hỗ trợ
- Dòng 487: 13.5. Tái lập kiểm chứng lỗi
- Dòng 517: 13.6. Tái lập môi trường Python sạch
- Dòng 549: 13.7. Báo cáo đầu ra
- Dòng 563: 14. Minh chứng kiểm thử
- Dòng 567: 14.1. Test Matrix
- Dòng 571: 14.2. Determinism và Mutation
- Dòng 575: 14.3. Unit Test Runner
- Dòng 579: 14.4. Toàn bộ kiểm thử T22
- Dòng 583: 14.5. Test Runner toàn dự án
- Dòng 587: 14.6. Kiểm chứng lỗi có chủ đích
- Dòng 591: 14.7. Kiểm thử lặp lại ba lần
- Dòng 595: 14.8. Kiểm thử môi trường sạch
- Dòng 599: 14.9. Báo cáo chi tiết
- Dòng 612: 15. Đánh giá yêu cầu T22 và R21
- Dòng 635: 16. Hạn chế và hướng phát triển
- Dòng 648: 17. Checklist bàn giao
- Dòng 676: 18. Tài liệu tham khảo
- Dòng 689: 19. Kết luận

### Vị trí nội dung theo tám tiêu chí


#### Ly thuyet

Số vị trí có từ khóa: 1.

- Dòng 140: | T22-04 | Biến chưa định nghĩa | UNDEFINED_VARIABLE | PASS |

#### Input / Output

Số vị trí có từ khóa: 7.

- Dòng 26: - Kiểm chứng Grammar đầu vào không bị thay đổi trong quá trình xử lý.
- Dòng 110: Mỗi ca kiểm thử có mã định danh, module, mô tả, dữ liệu đầu vào và kết quả kỳ vọng. Các trường như chuỗi kiểm tra, API endpoint và start symbol được bổ sung tùy theo mục tiêu của từng ca.
- Dòng 174: | T22-20 | Terminal yield | Các lá khớp chuỗi đầu vào | PASS |
- Dòng 204: Tính xác định yêu cầu cùng một dữ liệu đầu vào phải cho cùng một kết quả có cấu trúc qua nhiều lần thực thi.
- Dòng 229: T22-30 kiểm tra Grammar đầu vào và các Grammar trung gian qua các bước:
- Dòng 485: | `python scripts/run_tests.py --output-dir reports/custom` | Chọn thư mục báo cáo |
- Dòng 549: ### 13.7. Báo cáo đầu ra

#### Thuat toan

Số vị trí có từ khóa: 5.

- Dòng 31: T22 sử dụng các thuật toán và giao diện hiện có của dự án, không triển khai lại hoặc thay đổi thuật toán của các thành viên khác.
- Dòng 145: ### 6.2. CNF Pipeline
- Dòng 213: Các thuộc tính biến động theo môi trường như thời gian thực thi không được sử dụng để so sánh tính xác định của thuật toán.
- Dòng 252: | T22-30 | Pipeline no mutation | PASS |
- Dòng 391: Test lỗi được tạo có chủ đích để đánh giá Runner, không phải regression của thuật toán. File test tạm thời đã được xóa sau khi kiểm chứng.

#### Ma nguon

Số vị trí có từ khóa: 27.

- Dòng 38: | `tests/test_t22_matrix.py` | Kiểm thử Parser, CNF, CYK và API |
- Dòng 39: | `tests/test_t22_determinism.py` | Kiểm thử determinism và mutation |
- Dòng 40: | `tests/test_t22_runner.py` | Kiểm thử chức năng của Test Runner |
- Dòng 41: | `scripts/run_tests.py` | Điều phối toàn bộ Python và JavaScript tests |
- Dòng 68: Python tests được thực thi bằng Pytest. JavaScript tests được phát hiện tự động thông qua các file `.cjs` trong thư mục `tests` và thực thi bằng Node.js Test Runner.
- Dòng 104: Các lỗi như thiếu Node.js, thiếu file báo cáo, XML không hợp lệ, timeout hoặc subprocess trả exit code khác 0 đều khiến bộ kiểm thử không được đánh dấu PASS.
- Dòng 138: | T22-02 | Unicode arrow | Chuẩn hóa thành công | PASS |
- Dòng 279: - Không báo PASS khi subprocess có exit code khác 0.
- Dòng 281: - Xử lý thiếu Node.js, thiếu executable và timeout.
- Dòng 299: | Node.js | 24.20.0 |
- Dòng 355: Runner exit code: 0.
- Dòng 376: | Runner exit code | 1 | 1 |

#### Kiem thu

Số vị trí có từ khóa: 101.

- Dòng 1: # T22 - Test Matrix và Test Runner tổng
- Dòng 11: | Nội dung | Xây dựng test matrix và test runner tổng |
- Dòng 13: | Ngày kiểm thử | 12/12/2026 |
- Dòng 14: | Trạng thái | Hoàn thành triển khai và kiểm thử local |
- Dòng 18: T22 xây dựng bộ kiểm thử tổng hợp cho hệ thống CFG-CNF-CYK Visualizer nhằm đánh giá tính đúng đắn, ổn định và khả năng tái lập kết quả của toàn bộ ứng dụng.
- Dòng 22: - Tập trung kiểm thử Parser, CNF, CYK, parse tree, API và giao diện JavaScript.
- Dòng 23: - Chuẩn hóa dữ liệu kiểm thử bằng JSON fixture và mã ca kiểm thử.
- Dòng 24: - Bổ sung tối thiểu 18 ca kiểm thử có ý nghĩa.
- Dòng 27: - Xây dựng runner thực thi toàn bộ bộ kiểm thử bằng một lệnh.
- Dòng 37: | `tests/fixtures/t22_cases.json` | Dữ liệu của 25 ca kiểm thử Matrix |
- Dòng 38: | `tests/test_t22_matrix.py` | Kiểm thử Parser, CNF, CYK và API |
- Dòng 39: | `tests/test_t22_determinism.py` | Kiểm thử determinism và mutation |

#### Edge case

Số vị trí có từ khóa: 1.

- Dòng 635: ## 16. Hạn chế và hướng phát triển

#### Do phuc tap

Số vị trí có từ khóa: 0.

Chưa tìm thấy từ khóa; cần kiểm tra thủ công.

#### Trich dan

Số vị trí có từ khóa: 1.

- Dòng 676: ## 18. Tài liệu tham khảo

### Nguồn tham khảo được nhắc đến

- Dòng 678: 1. Pytest Documentation: https://docs.pytest.org/

### URL được ghi nhận

- https://docs.pytest.org/
- https://docs.pytest.org/en/stable/how-to/parametrize.html
- https://docs.python.org/3/library/subprocess.html
- https://docs.python.org/3/library/venv.html
- https://docs.python.org/3/library/xml.etree.elementtree.html
- https://docs.python.org/3/using/cmdline.html
- https://nodejs.org/api/test.html

### Tệp mã nguồn và dữ liệu được nhắc đến

- `.cjs`
- `scripts/run_tests.py`
- `test-report.json`
- `tests/fixtures/t22_cases.json`
- `tests/test_t22_determinism.py`
- `tests/test_t22_matrix.py`
- `tests/test_t22_runner.py`

## Tổng kết

| Thành viên | Tài liệu | Nhóm từ khóa tìm thấy | Vị trí nguồn | URL |
|---|---|---:|---:|---:|
| TV1 | T01-kien-truc-skeleton-docker.md | 6/8 | 0 | 0 |
| TV1 | T11-cnf-rule-index.md | 6/8 | 0 | 0 |
| TV1 | T13-cyk-init.md | 4/8 | 0 | 1 |
| TV1 | T14-cyk-core.md | 5/8 | 0 | 0 |
| TV1 | T15-test-cnf.md | 5/8 | 1 | 0 |
| TV1 | T21B-docker-ci.md | 5/8 | 0 | 0 |
| TV2 | T04-remove-epsilon.md | 8/8 | 9 | 1 |
| TV2 | T05-test-parser-epsilon.md | 7/8 | 7 | 2 |
| TV2 | T09-cnf-validator.md | 8/8 | 11 | 2 |
| TV2 | T12-cnf-diagnostics.md | 8/8 | 5 | 2 |
| TV2 | T16-test-cyk.md | 8/8 | 8 | 3 |
| TV3 | T06-remove-unit.md | 8/8 | 1 | 0 |
| TV3 | T08-terminal-binarization.md | 6/8 | 0 | 0 |
| TV3 | T10-cfg-input-ui.md | 5/8 | 0 | 1 |
| TV3 | T17-cyk-explanation.md | 5/8 | 0 | 0 |
| TV3 | T23-thuc-nghiem.md | 6/8 | 2 | 0 |
| TV4 | T18-backpointer.md | 6/8 | 0 | 2 |
| TV4 | T19-parse-tree-ui.md | 7/8 | 2 | 1 |
| TV4 | T20-cyk-table-ui.md | 6/8 | 0 | 1 |
| TV4 | T21-tich-hop-docker.md | 6/8 | 0 | 1 |
| TV4 | T21A-demo-script.md | 3/8 | 0 | 1 |
| TV5 | T02-cfg-parser.md | 7/8 | 0 | 0 |
| TV5 | T03-parser-errors.md | 8/8 | 4 | 4 |
| TV5 | T07-remove-useless.md | 8/8 | 3 | 5 |
| TV5 | T22-test-runner.md | 7/8 | 1 | 7 |

Lưu ý: không sử dụng số lượng từ khóa để khẳng định một tiêu chí đã đạt.

Cần đọc ngữ cảnh, kiểm tra tính đúng đắn và xác nhận nguồn thực sự được sử dụng.
