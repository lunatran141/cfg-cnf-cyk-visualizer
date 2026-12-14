# T24 - Bộ tài liệu nguồn tổng hợp

Thành viên tổng hợp: Tuấn - TV5.

Ngày tổng hợp: 14/12/2026.

Commit nền: `e459737e98a81fdeec63182ded35cda5221d2d09`.

Bản tập hợp 25 tài liệu đóng góp chính của 5 thành viên.

Nội dung được giữ lại để truy xuất và đối chiếu. Các liên kết tương đối được điều chỉnh theo vị trí mới.

Đây chưa phải báo cáo đã loại nội dung trùng. Các kết quả kiểm thử lịch sử được giữ nguyên.

## Mục lục tài liệu nguồn

1. [T01 - TV1: T01-kien-truc-skeleton-docker.md](#source-01)
2. [T02 - TV5: T02-cfg-parser.md](#source-02)
3. [T03 - TV5: T03-parser-errors.md](#source-03)
4. [T04 - TV2: T04-remove-epsilon.md](#source-04)
5. [T05 - TV2: T05-test-parser-epsilon.md](#source-05)
6. [T06 - TV3: T06-remove-unit.md](#source-06)
7. [T07 - TV5: T07-remove-useless.md](#source-07)
8. [T08 - TV3: T08-terminal-binarization.md](#source-08)
9. [T09 - TV2: T09-cnf-validator.md](#source-09)
10. [T10 - TV3: T10-cfg-input-ui.md](#source-10)
11. [T11 - TV1: T11-cnf-rule-index.md](#source-11)
12. [T12 - TV2: T12-cnf-diagnostics.md](#source-12)
13. [T13 - TV1: T13-cyk-init.md](#source-13)
14. [T14 - TV1: T14-cyk-core.md](#source-14)
15. [T15 - TV1: T15-test-cnf.md](#source-15)
16. [T16 - TV2: T16-test-cyk.md](#source-16)
17. [T17 - TV3: T17-cyk-explanation.md](#source-17)
18. [T18 - TV4: T18-backpointer.md](#source-18)
19. [T19 - TV4: T19-parse-tree-ui.md](#source-19)
20. [T20 - TV4: T20-cyk-table-ui.md](#source-20)
21. [T21A - TV4: T21-tich-hop-docker.md](#source-21)
22. [T21A-DEMO - TV4: T21A-demo-script.md](#source-22)
23. [T21B - TV1: T21B-docker-ci.md](#source-23)
24. [T22 - TV5: T22-test-runner.md](#source-24)
25. [T23 - TV3: T23-thuc-nghiem.md](#source-25)

<a id="source-01"></a>

## Nguồn 01 - T01 - TV1

- Tài liệu gốc: [T01-kien-truc-skeleton-docker.md](../contributions/TV1/T01-kien-truc-skeleton-docker.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T01-kien-truc-skeleton-docker.md).
- Nhánh chính: `feature/T01-kien-truc-skeleton-docker`.
- PR liên quan: [#1](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/1), [#2](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/2).
- Số dòng nguồn: 576.

# T01 Kiến trúc, GitHub, Flask Skeleton và Docker

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T01 |
| Nhánh GitHub | `feature/T01-kien-truc-skeleton-docker` |
| Người thực hiện | TV1 |
| Repository | `cfg-cnf-cyk-visualizer` |
| Nhóm công việc | Kiến trúc, GitHub, Flask skeleton và Docker |
| Đầu ra | Cấu trúc repository, module contract, khung ứng dụng, Docker image chạy cổng 5000 và CI |

---

## 2. Mục tiêu

T01 xây dựng nền móng kỹ thuật để các thành viên phát triển những task tiếp theo trên cùng một kiến trúc và quy trình thống nhất.

Các mục tiêu chính:

- Khởi tạo repository GitHub và cấu trúc nhánh.
- Tách mã nguồn theo module để giảm xung đột khi làm việc nhóm.
- Dựng Flask application skeleton.
- Tạo giao diện HTML, CSS và JavaScript cơ bản.
- Cung cấp endpoint kiểm tra trạng thái ứng dụng.
- Viết bộ test đầu tiên bằng Pytest.
- Đóng gói ứng dụng bằng Docker.
- Tạo GitHub Actions CI để tự động chạy test và build Docker.
- Thiết lập quy ước commit, Pull Request và tài liệu đóng góp.

T01 không cài đặt parser CFG, chuyển đổi CNF hoặc thuật toán CYK. Các chức năng đó được phát triển ở những task chuyên biệt sau.

---

## 3. Phạm vi thực hiện

### 3.1. Trong phạm vi

- Repository và Git workflow.
- Flask application factory.
- Blueprint và các route nền tảng.
- Endpoint `/` và `/health`.
- HTML/CSS/JavaScript skeleton.
- Pytest cho ứng dụng Flask.
- `Dockerfile` và `.dockerignore`.
- Workflow `.github/workflows/ci.yml`.
- README và tài liệu T01.

### 3.2. Ngoài phạm vi

- Phân tích cú pháp CFG.
- Chuyển đổi CFG sang CNF.
- Cài đặt thuật toán CYK.
- Dựng parse tree thật.
- Hoàn thiện giao diện sản phẩm cuối.
- Đánh giá hiệu năng thuật toán.

---

## 4. Công nghệ sử dụng

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ | Python 3.11.9 |
| Web framework | Flask |
| Giao diện | HTML, CSS, JavaScript |
| Kiểm thử | Pytest 9.2.0 |
| Đóng gói | Docker 29.0.1 |
| CI | GitHub Actions |
| Quản lý mã nguồn | Git và GitHub |
| Tài liệu | Markdown |

Phiên bản thư viện Python cụ thể được lưu trong `requirements.txt`.

---

## 5. Kiến trúc tổng thể

Ứng dụng sử dụng kiến trúc module, trong đó giao diện, route, thuật toán, model, service và kiểm thử được tách riêng.

```text
Người dùng
    |
    v
HTML / CSS / JavaScript
    |
    v
Flask Routes / API
    |
    v
Services
    |
    +--> Parser CFG
    +--> Chuyển CFG sang CNF
    +--> CNF Validator
    +--> Thuật toán CYK
    +--> Trace và Parse Tree
```

Trong T01, các module thuật toán mới được tạo vị trí trong kiến trúc, chưa chứa cài đặt thuật toán thật.

---

## 6. Cấu trúc repository

```text
cfg-cnf-cyk-visualizer/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── algorithms/
│   │   ├── cnf/
│   │   │   └── __init__.py
│   │   ├── cyk/
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── models/
│   │   └── __init__.py
│   ├── services/
│   │   └── __init__.py
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css
│   │   └── js/
│   │       └── app.js
│   ├── templates/
│   │   └── index.html
│   ├── __init__.py
│   └── routes.py
├── docs/
│   ├── contributions/
│   │   └── TV1/
│   │       └── T01-kien-truc-skeleton-docker.md
│   └── diagrams/
├── tests/
│   ├── __init__.py
│   └── test_app.py
├── .dockerignore
├── .env.example
├── .gitignore
├── Dockerfile
├── README.md
├── requirements.txt
└── run.py
```

### Ý nghĩa các thư mục chính

- `app/algorithms/cnf`: chứa các bước chuyển CFG sang CNF.
- `app/algorithms/cyk`: chứa thuật toán CYK và cấu trúc trace.
- `app/models`: chứa mô hình dữ liệu Grammar, Production và kết quả xử lý.
- `app/services`: điều phối parser, CNF, CYK và dữ liệu giao diện.
- `app/templates`: chứa template HTML.
- `app/static`: chứa CSS và JavaScript.
- `tests`: chứa các bộ kiểm thử tự động.
- `docs/contributions`: chứa tài liệu phần việc của từng thành viên.
- `.github/workflows`: chứa cấu hình GitHub Actions CI.

---

## 7. Module contract dự kiến

Để các thành viên có thể phát triển song song, các module cần trao đổi dữ liệu theo hợp đồng thống nhất.

### 7.1. Grammar

Mô hình Grammar dự kiến chứa:

- `variables`: tập biến.
- `terminals`: tập terminal.
- `productions`: tập production.
- `start_symbol`: ký hiệu bắt đầu.

### 7.2. Parser CFG

```text
Input:
    Văn bản CFG và ký hiệu bắt đầu

Output:
    Grammar hợp lệ hoặc danh sách lỗi theo dòng
```

### 7.3. Chuyển đổi CNF

```text
Input:
    Grammar hợp lệ

Output:
    Grammar ở dạng CNF và log từng bước chuyển đổi
```

### 7.4. Thuật toán CYK

```text
Input:
    Grammar CNF và chuỗi cần kiểm tra

Output:
    accepted, bảng CYK, trace và backpointer
```

### 7.5. Giao diện

Giao diện chỉ sử dụng dữ liệu trả về từ service; không cài thuật toán trực tiếp trong JavaScript.

---

## 8. Flask application skeleton

### 8.1. Application factory

Hàm `create_app()` trong `app/__init__.py` chịu trách nhiệm:

- Tạo Flask application.
- Nạp cấu hình mặc định.
- Cho phép test ghi đè cấu hình.
- Đăng ký Blueprint.

Application factory giúp mỗi test có thể tạo một ứng dụng độc lập và hỗ trợ mở rộng cấu hình theo môi trường.

### 8.2. Blueprint

`app/routes.py` định nghĩa `main_bp` để tách route khỏi phần khởi tạo ứng dụng.

Các endpoint của T01:

| Method | Endpoint | Chức năng |
|---|---|---|
| GET | `/` | Hiển thị giao diện chính |
| GET | `/health` | Trả về trạng thái cho CI và Docker |

Kết quả `/health`:

```json
{
  "service": "cfg-cnf-cyk-visualizer",
  "status": "healthy"
}
```

### 8.3. Giao diện skeleton

Giao diện hiện có:

- Form nhập CFG.
- Trường ký hiệu bắt đầu.
- Trường nhập chuỗi.
- Nút dùng dữ liệu ví dụ.
- Nút phân tích văn phạm.
- Khu vực hiển thị dữ liệu đầu vào.
- Trạng thái chờ dữ liệu.
- Responsive layout cơ bản.

Nút phân tích trong T01 mới minh họa luồng giao diện. Parser và CYK thật sẽ được tích hợp ở những task tiếp theo.

---

## 9. Quản lý cấu hình

File `.env.example` mô tả các biến môi trường:

```dotenv
PORT=5000
FLASK_DEBUG=0
```

- `PORT`: cổng ứng dụng, mặc định là 5000.
- `FLASK_DEBUG`: bật debug ở local khi bằng 1.

File `.env` thật bị loại khỏi Git bằng `.gitignore` để tránh đưa cấu hình riêng hoặc dữ liệu nhạy cảm lên repository.

---

## 10. Git workflow

Dự án sử dụng ba nhóm nhánh:

- `main`: phiên bản ổn định.
- `develop`: nhánh tích hợp.
- `feature/Txx-*`: nhánh thực hiện từng task.

Luồng làm việc:

```text
feature/Txx-* → Pull Request → develop → Pull Request → main
```

Nhánh của T01:

```text
feature/T01-kien-truc-skeleton-docker
```

### Quy ước commit

| Tiền tố | Ý nghĩa |
|---|---|
| `feat` | Thêm chức năng |
| `fix` | Sửa lỗi |
| `test` | Thêm hoặc sửa test |
| `docs` | Cập nhật tài liệu |
| `refactor` | Tái cấu trúc code |
| `chore` | Cấu hình và công việc hỗ trợ |

### Quy tắc bảo vệ nhánh

`main` và `develop` được bảo vệ bằng GitHub Rulesets:

- Không push trực tiếp.
- Không force push.
- Không xóa nhánh.
- Phải tạo Pull Request.
- Cần ít nhất một approval.
- Phải giải quyết conversation.
- Phải vượt qua CI checks.

---

## 11. Kiểm thử

File `tests/test_app.py` có bốn test:

| Test | Mục đích |
|---|---|
| `test_create_app` | Kiểm tra application factory |
| `test_home_page_returns_success` | Kiểm tra trang chính trả về 200 |
| `test_health_endpoint_returns_success` | Kiểm tra dữ liệu health endpoint |
| `test_unknown_page_returns_not_found` | Kiểm tra đường dẫn sai trả về 404 |

Lệnh chạy:

```powershell
python -m pytest -v
```

Kết quả local:

```text
4 passed in 0.21s
```

### Các trường hợp biên đã kiểm tra

- Tạo ứng dụng với cấu hình test.
- Truy cập trang chính.
- Kiểm tra chính xác JSON của health endpoint.
- Truy cập đường dẫn không tồn tại.

---

## 12. Docker

### 12.1. Mục tiêu

Docker giúp các thành viên chạy ứng dụng trong môi trường thống nhất, không phụ thuộc vào Python đã cài trên máy.

### 12.2. Thiết kế Dockerfile

Dockerfile thực hiện:

1. Sử dụng image `python:3.11-slim`.
2. Thiết lập biến môi trường Python và cổng 5000.
3. Cài dependencies từ `requirements.txt`.
4. Sao chép mã nguồn.
5. Tạo người dùng không phải root.
6. Khai báo cổng 5000.
7. Kiểm tra `/health` bằng Docker Healthcheck.
8. Chạy ứng dụng bằng `python run.py`.

### 12.3. Build image

```powershell
docker build -t cfg-cnf-cyk-visualizer:latest .
```

Kết quả đã kiểm tra:

- Docker build thành công.
- Image ID tại thời điểm kiểm thử: `2264a35d19b2`.
- Content size hiển thị: khoảng 51.3 MB.

### 12.4. Chạy container

```powershell
docker run -d --rm \
  -p 5000:5000 \
  --name cfg-cnf-cyk-app \
  cfg-cnf-cyk-visualizer:latest
```

Kết quả:

- Container chạy cổng 5000.
- `/health` trả về HTTP 200.
- Docker Healthcheck chuyển sang `healthy`.

---

## 13. GitHub Actions CI

Workflow `.github/workflows/ci.yml` chạy khi:

- Push lên `main`.
- Push lên `develop`.
- Push lên nhánh `feature/**`.
- Tạo Pull Request vào `main` hoặc `develop`.

CI có hai job:

### `test`

- Checkout mã nguồn.
- Cài Python 3.11.
- Cache pip.
- Cài dependencies.
- Chạy Pytest.

### `docker-build`

- Checkout mã nguồn.
- Build Docker image.
- Không push image lên registry.

Hai required checks dùng trong Rulesets:

```text
CI / test
CI / docker-build
```

---

## 14. Cách chạy dự án

### 14.1. Chạy local

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python run.py
```

Truy cập:

```text
http://127.0.0.1:5000
```

### 14.2. Chạy test

```powershell
python -m pytest -v
```

### 14.3. Chạy Docker

```powershell
docker build -t cfg-cnf-cyk-visualizer:latest .
docker run --rm -p 5000:5000 cfg-cnf-cyk-visualizer:latest
```

---

## 15. Kết quả đạt được

- Repository GitHub đã được khởi tạo.
- Đã thiết lập `main`, `develop` và nhánh feature của T01.
- README mô tả toàn diện dự án.
- Cấu trúc module đã sẵn sàng cho các task thuật toán.
- Flask application skeleton chạy local thành công.
- Giao diện skeleton nhận và hiển thị dữ liệu mẫu.
- Health endpoint trả về đúng trạng thái.
- Bốn test Flask đều pass.
- Docker image build thành công.
- Container chạy cổng 5000 và có trạng thái healthy.
- GitHub Actions tự động chạy test và build Docker.
- Rulesets có thể dùng các CI jobs làm required checks.

---

## 16. Lỗi gặp phải và cách xử lý

### Docker Engine chưa chạy

**Hiện tượng:** Docker CLI có phiên bản nhưng không kết nối được `dockerDesktopLinuxEngine`.

**Cách xử lý:** Mở Docker Desktop, chờ Engine running rồi kiểm tra bằng `docker info`.

### Chạy container trước khi build image

**Hiện tượng:** Docker không tìm thấy `cfg-cnf-cyk-visualizer:latest`.

**Cách xử lý:** Chạy `docker build` trước, kiểm tra bằng `docker image ls`, sau đó mới `docker run`.

### Thư mục `.venv` xuất hiện trong Git

**Hiện tượng:** VS Code hiển thị hơn một nghìn file untracked.

**Cách xử lý:** Tạo `.gitignore` và thêm `.venv/` trước khi stage.

### Cài Flask bị hủy

**Hiện tượng:** `Operation cancelled by user` và `ModuleNotFoundError`.

**Cách xử lý:** Kích hoạt lại `.venv`, cài Flask và Pytest riêng, sau đó kiểm tra import.

---

## 17. Hạn chế hiện tại

- Giao diện mới là skeleton, chưa sử dụng dữ liệu thuật toán thật.
- Parser CFG chưa được cài đặt.
- Chuyển đổi CNF và CYK chưa được cài đặt.
- Docker hiện chạy Flask development server, phù hợp demo đồ án nhưng chưa phải cấu hình production.
- Test mới kiểm tra phần khung Flask, chưa kiểm thử thuật toán.
- Chưa triển khai ứng dụng lên máy chủ công khai.

---

## 18. Hướng phát triển

- Tích hợp parser CFG và diagnostics.
- Xây dựng mô hình dữ liệu Grammar.
- Cài đặt từng bước chuyển CFG sang CNF.
- Tích hợp CNF validator.
- Cài đặt và trực quan hóa CYK.
- Lưu backpointer và dựng parse tree.
- Bổ sung test thuật toán, test tích hợp và đo hiệu năng.
- Hoàn thiện giao diện dựa trên dữ liệu thật.
- Cân nhắc dùng production WSGI server khi triển khai.

---

## 19. Nội dung cần nắm khi bảo vệ

TV1 cần giải thích được:

1. Vì sao sử dụng application factory và Blueprint.
2. Vai trò của từng thư mục trong kiến trúc.
3. Hợp đồng input/output giữa parser, CNF, CYK và UI.
4. Sự khác nhau giữa `main`, `develop` và `feature`.
5. Quy trình Pull Request và Rulesets.
6. Cách `.gitignore` và `.dockerignore` hoạt động.
7. Các layer chính của Dockerfile.
8. Lý do không chạy container bằng root.
9. Cách Docker Healthcheck kiểm tra ứng dụng.
10. Cách GitHub Actions chạy Pytest và build Docker.
11. Ý nghĩa của từng test Flask.
12. Giới hạn của skeleton so với sản phẩm hoàn chỉnh.

---

## 20. Minh chứng cần bổ sung

Trước khi tổng hợp báo cáo, bổ sung ảnh hoặc liên kết:

- [ ] Cây thư mục dự án trong VS Code.
- [ ] Kết quả `4 passed` của Pytest.
- [ ] Giao diện skeleton trên trình duyệt.
- [ ] JSON trả về từ `/health`.
- [ ] Docker image build thành công.
- [ ] Container có trạng thái `healthy`.
- [ ] GitHub Actions có hai job màu xanh.
- [ ] Rulesets có hai required status checks.
- [ ] Link Pull Request T01 vào `develop`.

---

## 21. Kết luận

T01 đã tạo nền móng kỹ thuật cho toàn bộ dự án. Repository có cấu trúc rõ ràng, ứng dụng Flask chạy được ở local và Docker, test tự động hoạt động, CI kiểm tra code trên GitHub và quy trình nhánh hỗ trợ năm thành viên phát triển song song. Các task tiếp theo có thể tập trung vào parser, CNF, CYK và giao diện mà không cần thiết lập lại môi trường hoặc kiến trúc dự án.


<a id="source-02"></a>

## Nguồn 02 - T02 - TV5

- Tài liệu gốc: [T02-cfg-parser.md](../contributions/TV5/T02-cfg-parser.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV5/T02-cfg-parser.md).
- Nhánh chính: `feature/T02-cfg-parser`.
- PR liên quan: [#3](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/3), [#15](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/15).
- Số dòng nguồn: 545.

# T02 - Parser CFG và Tokenizer

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T02 |
| Người thực hiện | Tuấn - TV5 |
| Nhóm công việc | Thuật toán cốt lõi |
| Hàm chính | parseGrammar |
| Nhánh GitHub | feature/T02-cfg-parser |
| Repository | cfg-cnf-cyk-visualizer |
| Nội dung báo cáo | R02, R04 |

## 2. Mục tiêu

- Xây dựng mô hình dữ liệu văn phạm phi ngữ cảnh.
- Phân tách văn bản CFG thành các token.
- Nhận diện biến, terminal, epsilon, mũi tên và dấu phân cách.
- Hỗ trợ terminal nhiều ký tự như id và num.
- Phân tích văn bản thành đối tượng Grammar.
- Kiểm tra tính hợp lệ của cú pháp và ký hiệu bắt đầu.
- Trả về thông tin lỗi có vị trí và gợi ý sửa.
- Cung cấp dữ liệu đầu vào cho các module CNF và CYK.
- Kiểm thử tự động bằng Pytest.

## 3. Cơ sở lý thuyết - R02

### 3.1. Định nghĩa CFG

Văn phạm phi ngữ cảnh (Context-Free Grammar) được định nghĩa:

G = (V, Σ, P, S)

Trong đó:

- V: tập hữu hạn các biến (non-terminal).
- Σ: tập hữu hạn các ký hiệu kết thúc (terminal).
- P: tập các luật sinh (production).
- S: ký hiệu bắt đầu, thuộc V.
- V và Σ không giao nhau.

Mỗi luật sinh có dạng:

A → α

Trong đó A thuộc V và α là một chuỗi hữu hạn các ký hiệu thuộc V hoặc Σ, có thể là chuỗi rỗng ε.

### 3.2. Ví dụ văn phạm

```text
S -> AB | id
A -> a
B -> num | ε
```

Các thành phần:

- V = {S, A, B}
- Σ = {a, id, num}
- S = S
- P gồm 5 luật sinh:

```text
S → AB
S → id
A → a
B → num
B → ε
```

### 3.3. Quy ước nhập văn phạm

| Thành phần | Quy ước | Ví dụ |
|---|---|---|
| Biến | Chữ cái in hoa, có thể kèm số và dấu nháy | S, A1, B' |
| Terminal | Chữ thường hoặc chữ số | a, b, 0, 1 |
| Terminal nhiều ký tự | Ưu tiên nhận diện id và num | id, num |
| Mũi tên | ASCII hoặc Unicode | ->, → |
| Phân cách | Dấu gạch đứng | \| |
| Epsilon | Ký hiệu chuỗi rỗng | ε |
| Khoảng trắng | Bỏ qua khoảng trắng và tab giữa token | A B |

Mỗi dòng chứa một biến vế trái và một hoặc nhiều lựa chọn ở vế phải.

Epsilon phải đứng riêng trong một lựa chọn luật sinh.

## 4. Mô hình dữ liệu Grammar

Mô hình Grammar được cài đặt bằng dataclass trong Python.

| Thuộc tính | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| variables | set[str] | Tập biến |
| terminals | set[str] | Tập terminal |
| productions | dict[str, set[tuple[str, ...]]] | Tập luật sinh |
| start_symbol | str | Ký hiệu bắt đầu |

Production được lưu bằng tuple để giữ đúng thứ tự ký hiệu.

Các luật sinh được lưu trong set để tránh trùng lặp.

Epsilon được biểu diễn bằng tuple rỗng:

```python
EPSILON = ()
```

Ví dụ:

```python
productions = {
    "S": {("A", "B"), ("id",)},
    "A": {("a",)},
    "B": {("num",), ()}
}
```

### 4.1. Các phương thức

| Phương thức | Chức năng |
|---|---|
| add_production | Thêm luật sinh |
| get_productions | Lấy các luật sinh của một biến |
| production_count | Đếm tổng số luật sinh |
| copy | Tạo bản sao độc lập |
| to_dict | Chuyển Grammar thành dữ liệu tương thích JSON |

Phương thức copy hỗ trợ các thuật toán chuyển đổi CFG sang CNF mà không làm thay đổi văn phạm ban đầu.

Phương thức to_dict sắp xếp các thành phần trước khi trả về, giúp kết quả biểu diễn nhất quán.

## 5. Thiết kế Tokenizer - R04

### 5.1. Đầu vào

Văn bản CFG do người dùng nhập.

### 5.2. Đầu ra

Danh sách Token.

Mỗi Token gồm:

- type: loại token.
- value: giá trị token.
- line: số dòng.
- column: vị trí cột.

Số dòng và số cột bắt đầu từ 1.

### 5.3. Các loại token

- VARIABLE: biến.
- TERMINAL: ký hiệu kết thúc.
- ARROW: mũi tên.
- PIPE: dấu phân cách.
- EPSILON: chuỗi rỗng.
- INVALID: ký hiệu không hợp lệ.

Khoảng trắng và tab được bỏ qua.

### 5.4. Thuật toán

1. Tách văn bản thành từng dòng.
2. Sử dụng biểu thức chính quy để nhận diện ký hiệu.
3. Ưu tiên nhận diện id và num trước terminal đơn.
4. Bỏ qua khoảng trắng.
5. Tạo Token kèm số dòng và cột.
6. Ghi nhận ký hiệu không hợp lệ bằng token INVALID.
7. Trả về danh sách token.

### 5.5. Ví dụ

Đầu vào:

```text
S -> AB | id | num | ε
```

Kết quả:

| Loại | Giá trị |
|---|---|
| VARIABLE | S |
| ARROW | -> |
| VARIABLE | A |
| VARIABLE | B |
| PIPE | \| |
| TERMINAL | id |
| PIPE | \| |
| TERMINAL | num |
| PIPE | \| |
| EPSILON | ε |

## 6. Thiết kế Parser CFG - R04

### 6.1. Hàm chính

```python
parseGrammar(text, start_symbol=None)
```

Tham số:

- text: văn bản CFG.
- start_symbol: ký hiệu bắt đầu tùy chọn.

Nếu không chỉ định start_symbol, parser chọn biến vế trái đầu tiên của văn phạm hợp lệ.

### 6.2. Kết quả trả về

ParseResult gồm:

- grammar: Grammar hợp lệ hoặc None.
- errors: danh sách lỗi.
- success: trạng thái phân tích.

### 6.3. Luồng xử lý

```text
Văn bản CFG
    |
    v
Tokenizer
    |
    v
Kiểm tra ký hiệu và cú pháp
    |
    v
Phân tích các production
    |
    v
Kiểm tra biến chưa khai báo
    |
    v
Kiểm tra ký hiệu bắt đầu
    |
    v
Grammar hoặc danh sách lỗi
```

### 6.4. Các bước thuật toán

1. Kiểm tra dữ liệu đầu vào rỗng hoặc sai kiểu.
2. Duyệt từng dòng văn phạm.
3. Bỏ qua dòng rỗng.
4. Phân tách token.
5. Kiểm tra ký hiệu không hợp lệ.
6. Kiểm tra số lượng mũi tên.
7. Kiểm tra vế trái là một biến hợp lệ.
8. Kiểm tra vế phải không rỗng.
9. Tách các production theo dấu phân cách.
10. Kiểm tra epsilon đứng riêng.
11. Xây dựng tập biến, terminal và production.
12. Kiểm tra biến chưa khai báo sau khi đọc toàn bộ văn phạm.
13. Kiểm tra ký hiệu bắt đầu nếu chưa có lỗi trước đó.
14. Trả về Grammar hoặc danh sách lỗi.

Việc kiểm tra biến sau khi đọc toàn bộ văn phạm cho phép xử lý các biến được tham chiếu trước khi khai báo.

## 7. Xử lý lỗi

Mỗi ParseError gồm:

| Thuộc tính | Ý nghĩa |
|---|---|
| line | Số dòng |
| column | Vị trí cột |
| content | Nội dung gây lỗi |
| message | Thông báo lỗi |
| suggestion | Gợi ý sửa |

Các trường hợp lỗi được xử lý:

- Văn phạm rỗng hoặc sai kiểu dữ liệu.
- Thiếu hoặc thừa mũi tên.
- Vế trái không hợp lệ.
- Vế phải rỗng.
- Production rỗng giữa các dấu phân cách.
- Ký hiệu không hợp lệ.
- Epsilon không đứng riêng.
- Biến chưa được khai báo.
- Ký hiệu bắt đầu không hợp lệ.

Parser trả về danh sách lỗi thay vì trả về Grammar chưa hợp lệ.

## 8. Ví dụ Input và Output

### 8.1. Văn phạm hợp lệ

Input:

```text
S -> AB | id
A -> a
B -> num | ε
```

Output khi gọi Grammar.to_dict():

```json
{
  "variables": ["A", "B", "S"],
  "terminals": ["a", "id", "num"],
  "productions": {
    "A": [["a"]],
    "B": [[], ["num"]],
    "S": [["A", "B"], ["id"]]
  },
  "start_symbol": "S"
}
```

Kết quả:

- success: True.
- errors: [].
- Tổng production: 5.

### 8.2. Văn phạm không hợp lệ

Input:

```text
S -> a@b
```

Output:

```text
success: False
grammar: None
line: 1
column: 7
content: S -> a@b
message: Ký hiệu không hợp lệ: @
suggestion: Xóa hoặc thay thế ký hiệu không hợp lệ.
```

## 9. Phân tích độ phức tạp

Gọi:

- n là tổng số ký tự đầu vào.
- t là tổng số token.
- e là số lỗi phát hiện.

Tokenizer có độ phức tạp thời gian O(n).

Parser duyệt các token để kiểm tra cú pháp và xây dựng Grammar.

Các thao tác tra cứu và thêm phần tử vào set hoặc dict có chi phí trung bình O(1), nếu coi chi phí xử lý mỗi ký hiệu là hằng số.

Chi phí sắp xếp danh sách lỗi là O(e log e).

Do đó:

- Thời gian phân tích: O(n + t + e log e).
- Bộ nhớ: O(n + t + e).

Phương thức to_dict có thêm chi phí sắp xếp biến, terminal và production. Chi phí này không thuộc quá trình parseGrammar chính.

## 10. Cấu trúc mã nguồn

| File | Chức năng |
|---|---|
| app/models/grammar.py | Mô hình dữ liệu Grammar |
| app/services/tokenizer.py | Phân tách token |
| app/services/parser.py | Phân tích cú pháp CFG |
| tests/test_parser.py | Unit test T02 |
| docs/contributions/TV5/T02-cfg-parser.md | Tài liệu đóng góp |

T02 không thay đổi Flask skeleton hoặc các module thuật toán khác.

## 11. Kiểm thử

### 11.1. Môi trường

- Hệ điều hành: Windows.
- Python: 3.11.9.
- Pytest: 9.2.0.
- IDE: Visual Studio Code.
- Môi trường ảo: .venv.

### 11.2. Chạy riêng test T02

```powershell
python -m pytest tests/test_parser.py -v
```

Kết quả thực tế:

```text
46 passed in 0.21s
```

### 11.3. Chạy toàn bộ test dự án

```powershell
python -m pytest -v
```

Kết quả thực tế:

```text
50 passed in 0.25s
```

### 11.4. Tổng hợp kết quả

| Nhóm kiểm thử | Tổng | PASS | FAIL |
|---|---:|---:|---:|
| Grammar Model | 8 | 8 | 0 |
| Tokenizer | 12 | 12 | 0 |
| Parser CFG | 26 | 26 | 0 |
| Tổng T02 | 46 | 46 | 0 |
| Flask skeleton T01 | 4 | 4 | 0 |
| Tổng toàn dự án | 50 | 50 | 0 |

### 11.5. Các trường hợp kiểm thử chính

| Trường hợp | Kết quả |
|---|---|
| Grammar hợp lệ | PASS |
| Thiếu mũi tên | PASS |
| Thừa mũi tên | PASS |
| Vế trái không hợp lệ | PASS |
| Dòng rỗng | PASS |
| Epsilon | PASS |
| Epsilon sử dụng sai | PASS |
| Ký hiệu không hợp lệ | PASS |
| Terminal id và num | PASS |
| Ký hiệu bắt đầu không hợp lệ | PASS |
| Biến chưa khai báo | PASS |
| Production trùng lặp | PASS |
| Production rỗng | PASS |
| Mũi tên Unicode | PASS |
| Nhiều lỗi trên nhiều dòng | PASS |
| Grammar copy không mutation | PASS |
| Kết quả biểu diễn nhất quán | PASS |
| Đầu vào sai kiểu | PASS |

### 11.6. Docker và CI

- Docker local: chưa kiểm thử.
- GitHub Actions CI: chưa xác nhận.
- Pull Request: chưa tạo.

Các trạng thái sẽ được cập nhật sau khi có kết quả thực tế.

## 12. Lỗi gặp phải và cách xử lý

### 12.1. Lỗi dây chuyền khi kiểm tra start symbol

Trong quá trình kiểm thử ban đầu, hai trường hợp:

```text
S -> a@b
S -> a |
```

trả về lỗi ký hiệu bắt đầu trước lỗi cú pháp chính.

Nguyên nhân:

Parser bỏ qua dòng lỗi trước khi đăng ký biến vế trái. Sau đó, bước kiểm tra start symbol tạo thêm lỗi phụ.

Cách xử lý:

```python
if not errors and grammar.start_symbol not in declared_variables:
```

Parser chỉ kiểm tra start symbol khi chưa có lỗi trước đó.

Kết quả:

- Thông báo lỗi chính được trả về đúng.
- Hai trường hợp lỗi đã được đưa vào unit test hồi quy.
- Toàn bộ 46 unit test T02 đều PASS.

## 13. Hạn chế hiện tại

- Chưa hỗ trợ mọi biến thể cú pháp CFG.
- Terminal nhiều ký tự hiện ưu tiên id và num.
- Tên biến tuân theo quy ước của tokenizer.
- Một số ký hiệu đặc biệt chưa được hỗ trợ làm terminal.
- Parser chưa có hệ thống mã lỗi nâng cao.
- Khi văn phạm đã có lỗi, kiểm tra start symbol được hoãn đến lần phân tích tiếp theo.
- Chưa tích hợp parser vào giao diện Flask.
- Cấu trúc Grammar cần được thống nhất với các module CNF và CYK.
- Chưa kiểm chứng kết quả trong môi trường Docker và GitHub Actions.

## 14. Hướng phát triển

- Hoàn thiện normalization và diagnostics trong T03.
- Bổ sung mã lỗi và chuẩn hóa thông báo lỗi.
- Hoàn thiện khả năng xử lý các biến thể nhập liệu theo yêu cầu nhóm.
- Tái sử dụng Grammar Model cho T07.
- Tích hợp bộ test T02 vào test runner tổng T22.

## 15. Nội dung cần nắm khi bảo vệ

1. Định nghĩa CFG và bốn thành phần V, Σ, P, S.
2. Sự khác nhau giữa biến và terminal.
3. Vai trò của tokenizer và parser.
4. Cách nhận diện terminal nhiều ký tự.
5. Cách biểu diễn epsilon bằng tuple rỗng.
6. Lý do dùng set, dict và tuple.
7. Cách kiểm tra biến chưa khai báo.
8. Cách xác định ký hiệu bắt đầu.
9. Cách thu thập thông tin lỗi.
10. Cách ngăn production trùng lặp.
11. Cách sao chép Grammar không mutation.
12. Độ phức tạp của tokenizer và parser.
13. Ý nghĩa của bộ 46 unit test.

## 16. Minh chứng

- [ ] Ảnh cây thư mục mã nguồn T02.
- [ ] Ảnh kiểm thử Grammar Model.
- [ ] Ảnh kiểm thử Tokenizer.
- [ ] Ảnh kiểm thử Parser CFG.
- [ ] Ảnh kết quả 46 passed của T02.
- [ ] Ảnh kết quả 50 passed của toàn dự án.
- [ ] Ảnh kiểm thử Docker.
- [ ] Link Pull Request.
- [ ] Kết quả GitHub Actions CI.

## 17. Khai báo sử dụng AI

Sử dụng ChatGPT để hỗ trợ thiết kế cấu trúc dữ liệu, xây dựng thuật toán, đề xuất unit test, phân tích lỗi và soạn thảo tài liệu kỹ thuật.

Mã nguồn đã được kiểm thử local bởi thành viên thực hiện. Thành viên cần nắm được nguyên lý hoạt động và chịu trách nhiệm kiểm tra nội dung trước khi bàn giao.

## 18. Kết luận

T02 đã xây dựng Grammar Model, Tokenizer và Parser CFG, đáp ứng các trường hợp kiểm thử hiện tại.

Parser có khả năng chuyển văn bản CFG thành dữ liệu có cấu trúc, kiểm tra cú pháp và trả về thông tin lỗi.

Kết quả kiểm thử local đạt 46/46 test T02 và 50/50 test toàn dự án.

Các module đã tạo là nền tảng để tiếp tục T03, chuyển đổi CFG sang CNF và tích hợp thuật toán CYK.


<a id="source-03"></a>

## Nguồn 03 - T03 - TV5

- Tài liệu gốc: [T03-parser-errors.md](../contributions/TV5/T03-parser-errors.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV5/T03-parser-errors.md).
- Nhánh chính: `feature/T03-parser-errors`.
- PR liên quan: [#4](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/4).
- Số dòng nguồn: 897.

# T03 - Chuẩn hóa Parser và Diagnostics CFG

## 1. Thông tin nhiệm vụ

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T03 |
| Thành viên | Tuấn - TV5 |
| Nhóm công việc | Thuật toán/Parser |
| Dự án | CFG-CNF-CYK Visualizer |
| Ngày bắt đầu | 25/11/2026 |
| Deadline | 25/11/2026 |
| Nhánh phát triển | feature/T03-parser-errors |
| Task tiền nhiệm | T02 - Parser CFG và Tokenizer |
| Đầu ra | Parser normalization, diagnostics, unit test và tài liệu Markdown |

## 2. Mục tiêu

T03 nâng cấp Parser CFG đã xây dựng trong T02 nhằm chuẩn hóa văn bản đầu vào, phát hiện lỗi có hệ thống và cung cấp thông báo lỗi rõ ràng cho người sử dụng.

Các mục tiêu chính:

- Chuẩn hóa khoảng trắng và ký hiệu tương đương.
- Hỗ trợ các ký hiệu Unicode được quy định.
- Giữ nguyên quy ước tên biến và terminal của T02.
- Phát hiện và phân loại lỗi văn phạm.
- Cung cấp mã lỗi thống nhất.
- Xác định chính xác dòng và cột lỗi trong văn bản gốc.
- Cung cấp thông điệp và gợi ý sửa lỗi.
- Hỗ trợ chuyển đổi kết quả sang JSON.
- Đảm bảo tương thích với các chức năng T01 và T02.

## 3. Phạm vi và yêu cầu nhiệm vụ

| STT | Yêu cầu | Kết quả thực hiện |
|---|---|---|
| 1 | Chuẩn hóa khoảng trắng, mũi tên, dấu phân cách và quy ước tên biến/terminal | Hoàn thành |
| 2 | Phân loại lỗi cú pháp, ký hiệu chưa khai báo và production rỗng | Hoàn thành |
| 3 | Trả về dòng, mã lỗi, thông điệp và gợi ý sửa | Hoàn thành |
| 4 | Kiểm thử định dạng tương đương, Unicode, lỗi liên tiếp và input rất ngắn | Hoàn thành |
| 5 | Bàn giao normalization, diagnostics, test và file Markdown | Hoàn thành phần local |

T03 không thực hiện các thuật toán chuyển đổi CNF hoặc phân tích CYK.

## 4. Cơ sở lý thuyết

### 4.1. Văn phạm phi ngữ cảnh

Văn phạm phi ngữ cảnh CFG được biểu diễn bởi bộ bốn thành phần:

G = (V, Σ, P, S)

Trong đó:

- V: tập ký hiệu biến.
- Σ: tập ký hiệu kết thúc.
- P: tập luật sinh.
- S: ký hiệu bắt đầu.

Mỗi luật sinh CFG có dạng:

A → α

Trong đó A là một biến và α là chuỗi gồm các biến, terminal hoặc epsilon.

### 4.2. Chuẩn hóa đầu vào

Normalization là quá trình đưa những cách biểu diễn tương đương của văn bản về một định dạng thống nhất trước khi phân tích cú pháp.

Ví dụ:

~~~text
  S   →   A B ｜ id
  A   →   a
  B   →   ε
~~~

Sau khi chuẩn hóa:

~~~text
S -> A B | id
A -> a
B -> ε
~~~

Quá trình này không chuyển đổi CFG sang CNF và không làm thay đổi các luật sinh hợp lệ.

### 4.3. Diagnostics

Diagnostics là cơ chế thu thập, phân loại và trình bày thông tin lỗi trong quá trình phân tích văn phạm.

Một lỗi cần cung cấp:

- Vị trí dòng.
- Vị trí cột.
- Mã lỗi.
- Nội dung liên quan.
- Thông điệp mô tả.
- Gợi ý khắc phục.

Diagnostics giúp người dùng xác định nguyên nhân lỗi và chỉnh sửa văn phạm trước khi tiếp tục các thuật toán xử lý CFG.

## 5. Kiến trúc chương trình

### 5.1. Luồng xử lý

~~~mermaid
flowchart TD
    A[CFG Input] --> B[Normalizer]
    B --> C[Tokenizer]
    C --> D[Parser CFG]
    D --> E{Co loi?}
    E -->|Khong| F[Grammar Model]
    E -->|Co| G[Diagnostics]
    F --> H[ParseResult]
    G --> H
    H --> I[JSON-compatible data]
~~~

### 5.2. Các module

| Module | Trách nhiệm |
|---|---|
| grammar.py | Lưu trữ mô hình Grammar |
| tokenizer.py | Phân tách các token |
| normalizer.py | Chuẩn hóa đầu vào và ánh xạ vị trí |
| diagnostics.py | Quản lý mã lỗi và thông tin lỗi |
| parser.py | Điều phối quá trình phân tích CFG |
| test_parser_errors.py | Kiểm thử chức năng T03 |

Grammar Model và Tokenizer được kế thừa từ T02.

## 6. Xây dựng Normalizer

### 6.1. Quy tắc chuẩn hóa

| Thành phần | Đầu vào | Kết quả |
|---|---|---|
| Mũi tên Unicode | → | -> |
| Mũi tên ASCII | -> | -> |
| Dấu phân cách Unicode | ｜ | Dấu pipe ASCII |
| Khoảng trắng liên tiếp | Nhiều dấu cách | Một dấu cách |
| Tab | Ký tự tab | Dấu cách |
| Khoảng trắng Unicode | NBSP | Dấu cách |
| Khoảng trắng đầu/cuối dòng | Có | Loại bỏ |
| Dòng rỗng | Có | Giữ vị trí dòng |
| Tên biến | A1, S0, B' | Giữ nguyên |
| Terminal | a, id, num | Giữ nguyên |
| Epsilon | ε | Giữ nguyên |
| Ký hiệu không hợp lệ | @, #, $ | Giữ lại để báo lỗi |

Normalizer không tự động chuyển đổi chữ hoa thành chữ thường hoặc ngược lại.

Điều này đảm bảo không làm thay đổi ý nghĩa của biến và terminal.

### 6.2. Cấu trúc NormalizedLine

| Thuộc tính | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| original | str | Nội dung dòng gốc |
| text | str | Nội dung dòng chuẩn hóa |
| line | int | Số dòng |
| column_map | tuple[int, ...] | Ánh xạ vị trí cột |

NormalizedLine sử dụng dataclass với frozen=True nhằm hạn chế thay đổi dữ liệu sau khi khởi tạo.

### 6.3. Các hàm chính

| Hàm | Chức năng |
|---|---|
| normalize_line() | Chuẩn hóa một dòng |
| normalize_lines() | Chuẩn hóa nhiều dòng |
| normalize_grammar() | Trả về toàn bộ văn bản chuẩn hóa |
| original_column() | Khôi phục vị trí cột trong văn bản gốc |

### 6.4. Thuật toán chuẩn hóa

~~~text
Input: Một dòng văn phạm
Output: NormalizedLine

1. Khởi tạo danh sách ký tự kết quả.
2. Khởi tạo danh sách ánh xạ vị trí cột.
3. Duyệt từng ký tự trong dòng gốc.
4. Nếu là khoảng trắng:
   - Loại bỏ khoảng trắng đầu dòng.
   - Gộp khoảng trắng liên tiếp.
5. Nếu là ký hiệu tương đương:
   - Thay thế bằng ký hiệu chuẩn.
6. Nếu là ký hiệu khác:
   - Giữ nguyên ký hiệu.
7. Lưu vị trí gốc tương ứng với mỗi ký tự đầu ra.
8. Loại bỏ khoảng trắng cuối dòng.
9. Trả về NormalizedLine.
~~~

### 6.5. Ánh xạ vị trí cột

Ví dụ đầu vào:

~~~text
S → a@
~~~

Văn bản chuẩn hóa:

~~~text
S -> a@
~~~

Bảng ánh xạ:

| Cột chuẩn hóa | Ký tự | Cột gốc |
|---:|---|---:|
| 1 | S | 1 |
| 2 | Space | 2 |
| 3 | - | 3 |
| 4 | > | 3 |
| 5 | Space | 4 |
| 6 | a | 5 |
| 7 | @ | 6 |

column_map:

~~~python
(1, 2, 3, 3, 4, 5, 6)
~~~

Ký hiệu @ được phát hiện tại cột 7 trong văn bản chuẩn hóa nhưng nằm tại cột 6 trong văn bản gốc.

Hàm original_column(7) trả về 6.

Nhờ đó, parser không báo sai vị trí lỗi khi ký hiệu Unicode được thay thế bằng nhiều ký tự ASCII.

### 6.6. Tính nhất quán

Normalizer được kiểm thử tính idempotence:

N(N(x)) = N(x)

Chuẩn hóa lại văn bản đã chuẩn hóa không làm thay đổi kết quả trong các trường hợp được kiểm thử.

## 7. Xây dựng Diagnostics

### 7.1. ErrorCode

ErrorCode sử dụng StrEnum của Python 3.11 để quản lý các mã lỗi.

| STT | Mã lỗi | Ý nghĩa | Hướng khắc phục |
|---:|---|---|---|
| 1 | EMPTY_INPUT | Văn phạm rỗng | Nhập ít nhất một luật sinh |
| 2 | INVALID_INPUT_TYPE | Sai kiểu đầu vào | Sử dụng dữ liệu dạng chuỗi |
| 3 | INVALID_SYMBOL | Ký hiệu không hợp lệ | Xóa hoặc thay thế ký hiệu |
| 4 | MISSING_ARROW | Thiếu mũi tên | Bổ sung mũi tên |
| 5 | MULTIPLE_ARROWS | Nhiều mũi tên | Giữ một mũi tên mỗi dòng |
| 6 | INVALID_LHS | Vế trái không hợp lệ | Sử dụng một biến hợp lệ |
| 7 | EMPTY_RHS | Vế phải rỗng | Bổ sung luật sinh hoặc epsilon |
| 8 | EMPTY_PRODUCTION | Production rỗng | Bổ sung production hoặc xóa dấu phân cách thừa |
| 9 | INVALID_EPSILON | Epsilon sử dụng sai | Đặt epsilon riêng trong một production |
| 10 | UNDEFINED_VARIABLE | Biến chưa khai báo | Bổ sung luật sinh cho biến |
| 11 | INVALID_START_SYMBOL | Ký hiệu bắt đầu không hợp lệ | Chọn biến đã khai báo |

### 7.2. Cấu trúc ParseError

| Thuộc tính | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| line | int | Dòng xảy ra lỗi |
| column | int | Cột xảy ra lỗi |
| code | ErrorCode | Mã định danh lỗi |
| content | str | Nội dung văn bản liên quan |
| message | str | Thông báo lỗi |
| suggestion | str | Gợi ý sửa lỗi |

ParseError hỗ trợ phương thức to_dict() để chuyển dữ liệu sang dạng tương thích JSON.

### 7.3. Class Diagnostics

| Phương thức | Chức năng |
|---|---|
| add() | Thêm lỗi mới |
| errors | Trả về danh sách lỗi đã sắp xếp |
| has_errors | Kiểm tra có lỗi hay không |
| count() | Đếm tổng số lỗi |
| to_dict() | Chuyển danh sách lỗi thành dictionary |
| clear() | Xóa toàn bộ lỗi |

Danh sách lỗi được sắp xếp theo thứ tự dòng và cột tăng dần.

Danh sách trả về từ thuộc tính errors là danh sách mới, giúp tránh việc chỉnh sửa trực tiếp danh sách nội bộ.

### 7.4. Ví dụ dữ liệu lỗi

Input:

~~~text
S → a@b
~~~

Kết quả lỗi:

~~~json
{
    "line": 1,
    "column": 6,
    "code": "INVALID_SYMBOL",
    "content": "S → a@b",
    "message": "Ký hiệu không hợp lệ: @",
    "suggestion": "Xóa hoặc thay thế ký hiệu không hợp lệ."
}
~~~

## 8. Nâng cấp Parser CFG

### 8.1. Giao diện hàm

~~~python
parseGrammar(
    text: str,
    start_symbol: str | None = None,
) -> ParseResult
~~~

Tên hàm parseGrammar được giữ nguyên từ T02.

### 8.2. ParseResult

| Thuộc tính | Ý nghĩa |
|---|---|
| grammar | Grammar hợp lệ hoặc None |
| errors | Danh sách ParseError |
| success | Trạng thái phân tích |
| to_dict() | Chuyển kết quả sang dữ liệu tương thích JSON |

Nếu văn phạm không hợp lệ, parser không trả về Grammar chưa hoàn chỉnh.

### 8.3. Thuật toán tổng quát

~~~text
Input: Văn bản CFG và ký hiệu bắt đầu tùy chọn
Output: ParseResult

1. Khởi tạo Grammar và Diagnostics.
2. Kiểm tra kiểu dữ liệu đầu vào.
3. Kiểm tra văn phạm rỗng.
4. Chuẩn hóa ký tự xuống dòng.
5. Chuẩn hóa văn bản CFG.
6. Duyệt từng dòng:
   6.1. Bỏ qua dòng rỗng.
   6.2. Phân tách token.
   6.3. Kiểm tra ký hiệu không hợp lệ.
   6.4. Kiểm tra số lượng mũi tên.
   6.5. Kiểm tra vế trái.
   6.6. Kiểm tra vế phải.
   6.7. Tách các production.
   6.8. Kiểm tra production rỗng.
   6.9. Kiểm tra epsilon.
   6.10. Xây dựng Grammar.
7. Kiểm tra các biến tham chiếu chưa khai báo.
8. Xác định ký hiệu bắt đầu.
9. Nếu không có lỗi trước đó, kiểm tra ký hiệu bắt đầu.
10. Nếu có lỗi:
    - Sắp xếp diagnostics.
    - Trả về grammar=None và danh sách lỗi.
11. Nếu không có lỗi:
    - Trả về Grammar hợp lệ.
~~~

### 8.4. Xử lý nhiều lỗi

Parser tiếp tục xử lý các dòng tiếp theo sau khi phát hiện lỗi tại một dòng.

Ví dụ:

~~~text
S → @
A b
B →
a → b
C → a || b
~~~

Kết quả:

| Dòng | Mã lỗi |
|---:|---|
| 1 | INVALID_SYMBOL |
| 2 | MISSING_ARROW |
| 3 | EMPTY_RHS |
| 4 | INVALID_LHS |
| 5 | EMPTY_PRODUCTION |

Parser không dừng toàn bộ quá trình ngay khi phát hiện lỗi đầu tiên.

Một số lỗi cú pháp trên cùng một dòng được xử lý theo thứ tự ưu tiên, do đó không đảm bảo phát hiện mọi lỗi có thể có trên dòng đó.

### 8.5. Kiểm tra biến chưa khai báo

Ví dụ:

~~~text
S → AB
A → a
~~~

Biến B xuất hiện tại vế phải nhưng không có luật sinh khai báo tại vế trái.

Parser trả về mã lỗi UNDEFINED_VARIABLE.

Việc kiểm tra được thực hiện sau khi đọc toàn bộ văn phạm để hỗ trợ khai báo biến ở các dòng phía sau.

Đây là quy tắc kiểm tra đầu vào của dự án, không phải điều kiện bắt buộc của mọi định nghĩa CFG tổng quát.

### 8.6. Hạn chế lỗi dây chuyền

Ví dụ:

~~~text
S → a@b
~~~

Parser trả về INVALID_SYMBOL.

Việc kiểm tra ký hiệu bắt đầu được bỏ qua nếu đã có lỗi trước đó nhằm hạn chế thông báo INVALID_START_SYMBOL phát sinh do quá trình phân tích chưa hoàn chỉnh.

### 8.7. Hỗ trợ ký tự xuống dòng

Parser hỗ trợ:

- LF: hệ điều hành Linux.
- CRLF: hệ điều hành Windows.
- CR: một số định dạng văn bản cũ.

Các kiểu xuống dòng được chuẩn hóa trước khi phân tích.

## 9. Ví dụ kết quả phân tích

### 9.1. Văn phạm hợp lệ

Input:

~~~text
S → id ｜ ε
~~~

Output:

~~~json
{
    "success": true,
    "grammar": {
        "variables": ["S"],
        "terminals": ["id"],
        "productions": {
            "S": [
                [],
                ["id"]
            ]
        },
        "start_symbol": "S"
    },
    "errors": []
}
~~~

Epsilon được biểu diễn bằng tuple rỗng trong Grammar và danh sách rỗng trong JSON.

### 9.2. Văn phạm không hợp lệ

Input:

~~~text
S → a@b
~~~

Output:

~~~json
{
    "success": false,
    "grammar": null,
    "errors": [
        {
            "line": 1,
            "column": 6,
            "code": "INVALID_SYMBOL",
            "content": "S → a@b",
            "message": "Ký hiệu không hợp lệ: @",
            "suggestion": "Xóa hoặc thay thế ký hiệu không hợp lệ."
        }
    ]
}
~~~

## 10. Phân tích độ phức tạp

Quy ước:

- n: tổng số ký tự đầu vào.
- t: tổng số token.
- r: tổng số lần tham chiếu biến.
- e: tổng số lỗi.

### 10.1. Normalizer

Mỗi ký tự được duyệt một lần.

- Thời gian: O(n).
- Bộ nhớ bổ sung: O(n).

Bộ nhớ bổ sung dùng để lưu văn bản chuẩn hóa và ánh xạ vị trí cột.

### 10.2. Parser

Parser duyệt các token, xây dựng luật sinh và kiểm tra biến tham chiếu.

Với giả định thao tác tra cứu set và dictionary có độ phức tạp trung bình O(1):

- Phân tích token: O(t).
- Kiểm tra biến tham chiếu: O(r).
- Bộ nhớ lưu Grammar và tham chiếu: O(t).

### 10.3. Diagnostics

- Thêm lỗi: O(1) trung bình.
- Sắp xếp một lần danh sách lỗi: O(e log e).
- Bộ nhớ lưu lỗi: O(e), tính theo số bản ghi.

### 10.4. Tổng hợp

Độ phức tạp thời gian ước tính:

O(n + t + r + e log e)

Độ phức tạp bộ nhớ bổ sung:

O(n + t + e)

Các biểu thức trên sử dụng mô hình chi phí thông thường, chưa tính chi tiết chi phí sao chép chuỗi, hash chuỗi, sắp xếp các tập trong Grammar.to_dict() và kích thước JSON đầu ra.

Đây là phân tích lý thuyết, không phải kết quả benchmark thực nghiệm.

## 11. Kiểm thử

### 11.1. Môi trường

| Thành phần | Thông tin |
|---|---|
| Hệ điều hành local | Windows |
| Python | 3.11.9 |
| IDE | Visual Studio Code |
| Terminal | PowerShell |
| Môi trường ảo | .venv |
| Framework kiểm thử | Pytest |

### 11.2. Kiểm thử Normalizer

| Mã test | Nội dung | Kết quả |
|---|---|---|
| NM01 | Mũi tên ASCII | PASS |
| NM02 | Mũi tên Unicode | PASS |
| NM03 | Pipe ASCII | PASS |
| NM04 | Pipe Unicode | PASS |
| NM05 | Khoảng trắng đầu dòng | PASS |
| NM06 | Khoảng trắng cuối dòng | PASS |
| NM07 | Khoảng trắng liên tiếp | PASS |
| NM08 | Tab | PASS |
| NM09 | Khoảng trắng Unicode | PASS |
| NM10 | Tên biến | PASS |
| NM11 | Tên terminal | PASS |
| NM12 | Epsilon | PASS |
| NM13 | Input rỗng | PASS |
| NM14 | Input chỉ chứa khoảng trắng | PASS |
| NM15 | Input một ký tự | PASS |
| NM16 | Dòng rỗng | PASS |
| NM17 | Giữ ký hiệu không hợp lệ | PASS |
| NM18 | Idempotence | PASS |
| NM19 | Ánh xạ vị trí cột | PASS |
| NM20 | Số dòng | PASS |

Tổng cộng: 20 test.

### 11.3. Kiểm thử Diagnostics

| Mã test | Nội dung | Kết quả |
|---|---|---|
| DG01 | Số lượng mã lỗi | PASS |
| DG02 | Giá trị mã lỗi | PASS |
| DG03 | Diagnostics rỗng | PASS |
| DG04 | Thêm lỗi | PASS |
| DG05 | Các thuộc tính lỗi | PASS |
| DG06 | Chuyển lỗi thành dictionary | PASS |
| DG07 | JSON serialization | PASS |
| DG08 | Sắp xếp theo dòng | PASS |
| DG09 | Sắp xếp theo cột | PASS |
| DG10 | Tính độc lập của danh sách lỗi | PASS |
| DG11 | Xóa diagnostics | PASS |
| DG12 | Kiểu dữ liệu ParseError | PASS |

Tổng cộng: 12 test.

### 11.4. Kiểm thử Parser T03

| Mã test | Nội dung | Kết quả |
|---|---|---|
| PS01 | Các định dạng tương đương | PASS |
| PS02 | Mũi tên Unicode | PASS |
| PS03 | Pipe Unicode | PASS |
| PS04 | Khoảng trắng Unicode | PASS |
| PS05 | Input rỗng | PASS |
| PS06 | Input chỉ chứa khoảng trắng | PASS |
| PS07 | Input sai kiểu | PASS |
| PS08 | Ký hiệu không hợp lệ | PASS |
| PS09 | Thiếu mũi tên | PASS |
| PS10 | Nhiều mũi tên | PASS |
| PS11 | Vế trái không hợp lệ | PASS |
| PS12 | Vế phải rỗng | PASS |
| PS13 | Production rỗng ở giữa | PASS |
| PS14 | Production rỗng ở đầu | PASS |
| PS15 | Production rỗng ở cuối | PASS |
| PS16 | Epsilon không hợp lệ | PASS |
| PS17 | Biến chưa khai báo | PASS |
| PS18 | Ký hiệu bắt đầu không hợp lệ | PASS |
| PS19 | Vị trí cột gốc | PASS |
| PS20 | Nội dung dòng gốc | PASS |
| PS21 | Vị trí sau dòng rỗng | PASS |
| PS22 | Nhiều ký hiệu không hợp lệ | PASS |
| PS23 | Lỗi liên tiếp trên nhiều dòng | PASS |
| PS24 | Input rất ngắn | PASS |
| PS25 | JSON kết quả hợp lệ | PASS |
| PS26 | JSON kết quả lỗi | PASS |
| PS27 | Các kiểu xuống dòng | PASS |
| PS28 | Hạn chế lỗi dây chuyền start symbol | PASS |

Tổng cộng: 28 test.

### 11.5. Tổng hợp kết quả

| Bộ kiểm thử | Tổng số test | PASS | FAIL |
|---|---:|---:|---:|
| Normalizer | 20 | 20 | 0 |
| Diagnostics | 12 | 12 | 0 |
| Parser T03 | 28 | 28 | 0 |
| Tổng T03 | 60 | 60 | 0 |
| Hồi quy T02 | 46 | 46 | 0 |
| Hồi quy T01 | 4 | 4 | 0 |
| Toàn dự án | 110 | 110 | 0 |

Kết quả PASS được ghi nhận theo xác nhận kiểm thử local của thành viên thực hiện.

### 11.6. Lệnh kiểm thử

Kiểm tra cú pháp:

~~~powershell
python -m py_compile app/services/normalizer.py app/services/diagnostics.py app/services/parser.py tests/test_parser_errors.py
~~~

Kiểm thử riêng T03:

~~~powershell
python -m pytest tests/test_parser_errors.py -v
~~~

Kiểm thử toàn dự án:

~~~powershell
python -m pytest -v
~~~

## 12. Các file đóng góp

| File | Loại thay đổi | Nội dung |
|---|---|---|
| app/services/normalizer.py | Tạo mới | Chuẩn hóa văn phạm |
| app/services/diagnostics.py | Tạo mới | Quản lý mã lỗi và diagnostics |
| app/services/parser.py | Cập nhật | Tích hợp normalization và diagnostics |
| tests/test_parser_errors.py | Tạo mới | 60 unit test T03 |
| docs/contributions/TV5/T03-parser-errors.md | Tạo mới | Tài liệu bàn giao T03 |

Không chủ động thay đổi Grammar Model, Tokenizer hoặc bộ test T01 và T02.

## 13. So sánh trước và sau T03

| Chức năng | T02 | T03 |
|---|---|---|
| Grammar Model | Có | Tái sử dụng |
| Tokenizer | Có | Tái sử dụng |
| Parser CFG | Có | Nâng cấp |
| Chuẩn hóa riêng biệt | Chưa có | Có |
| Mũi tên Unicode | Có | Có chuẩn hóa |
| Pipe Unicode | Chưa hỗ trợ | Có |
| Khoảng trắng Unicode | Hạn chế | Có chuẩn hóa |
| Mã lỗi | Chưa có | 11 mã lỗi |
| Dòng và cột lỗi | Có | Ánh xạ về văn bản gốc |
| Gợi ý sửa lỗi | Có | Tiếp tục hỗ trợ |
| ParseResult.to_dict() | Chưa có | Có |
| Quản lý danh sách lỗi | Cơ bản | Diagnostics |
| Unit test bổ sung | 46 | 60 |

## 14. Các vấn đề gặp phải

### 14.1. Sai lệch vị trí cột

Nguyên nhân:

Ký hiệu mũi tên Unicode có một ký tự, trong khi mũi tên ASCII có hai ký tự.

Giải pháp:

Sử dụng column_map để khôi phục vị trí gốc.

### 14.2. Khác biệt giữa các kiểu xuống dòng

Nguyên nhân:

Văn bản từ Windows và Linux có thể sử dụng ký tự xuống dòng khác nhau.

Giải pháp:

Chuẩn hóa CRLF và CR thành LF trước khi phân tích.

### 14.3. Lỗi chạy script kiểm thử

Nguyên nhân:

Script sử dụng PowerShell here-string được dán nhầm vào Python Shell.

Hậu quả:

Phát sinh SyntaxError, IndentationError và kết quả đếm 0 test.

Giải pháp:

Chạy script đúng môi trường PowerShell và bổ sung bộ unit test Pytest.

Không sử dụng kết quả 0 test làm bằng chứng kiểm thử thành công.

### 14.4. Tương thích với T02

Giải pháp:

- Giữ nguyên tên hàm parseGrammar().
- Giữ các thuộc tính kết quả chính.
- Tái sử dụng Grammar và Tokenizer.
- Chạy lại toàn bộ bộ test hồi quy.

## 15. Hạn chế

- Chỉ hỗ trợ quy ước tên biến và terminal của T02.
- Terminal nhiều ký tự vẫn giới hạn theo quy tắc Tokenizer hiện tại.
- Không hỗ trợ tất cả ký hiệu Unicode có thể tồn tại.
- Không tự động sửa lỗi cú pháp.
- Không đảm bảo phát hiện mọi lỗi trên cùng một dòng.
- Có thể phát sinh lỗi biến chưa khai báo nếu dòng khai báo biến chứa lỗi cú pháp.
- Vị trí cột tính theo ký tự trong chuỗi Python, không phải độ rộng hiển thị của tab hoặc ký tự Unicode.
- Lỗi start symbol sử dụng vị trí quy ước dòng 1, cột 1.
- Chưa tích hợp hiển thị diagnostics trên giao diện frontend.
- Chưa xác nhận khả năng tương thích với mọi thành phần tích hợp trong tương lai.
- Chưa kiểm thử Docker local.

## 16. Hướng phát triển

- Tích hợp diagnostics vào giao diện nhập CFG.
- Hiển thị vị trí lỗi trực tiếp trong trình nhập văn bản.
- Mở rộng quy ước terminal nếu nhóm thống nhất.
- Hỗ trợ cảnh báo bên cạnh lỗi.
- Bổ sung kiểm thử sinh dữ liệu và trường hợp biên.
- Kiểm thử tích hợp với pipeline chuyển đổi CNF và CYK.

## 17. Nội dung phục vụ bảo vệ đồ án

### Câu 1. Tại sao cần Normalizer?

Normalizer giúp các định dạng nhập tương đương được đưa về một cách biểu diễn thống nhất, giảm sự phụ thuộc vào cách người dùng nhập văn phạm.

### Câu 2. Tại sao cần column_map?

Vì quá trình chuẩn hóa có thể thay đổi số lượng ký tự. column_map giúp xác định đúng vị trí lỗi trong văn bản gốc.

### Câu 3. Tại sao cần mã lỗi?

Mã lỗi giúp phân loại lỗi thống nhất, hỗ trợ kiểm thử tự động và giúp frontend xử lý từng nhóm lỗi mà không phụ thuộc vào nội dung thông báo.

### Câu 4. Tại sao kiểm tra biến chưa khai báo sau khi đọc toàn bộ CFG?

Vì một biến có thể được sử dụng trước khi luật sinh của biến đó xuất hiện ở các dòng tiếp theo.

### Câu 5. Tại sao epsilon phải đứng riêng?

Epsilon đại diện cho chuỗi rỗng. Trong định dạng nhập của dự án, epsilon phải được biểu diễn thành một production riêng để tránh cách viết mơ hồ.

### Câu 6. Parser có dừng khi phát hiện lỗi đầu tiên không?

Không. Parser tiếp tục kiểm tra các dòng khác và tập hợp lỗi. Tuy nhiên, một số lỗi nghiêm trọng sẽ khiến parser bỏ qua những bước còn lại của dòng hiện tại.

### Câu 7. T03 có làm thay đổi thuật toán T02 không?

T03 bổ sung bước chuẩn hóa và nâng cấp cơ chế báo lỗi, đồng thời giữ lại mô hình Grammar, Tokenizer và chức năng phân tích chính của T02.

### Câu 8. Tại sao khi có lỗi lại trả về grammar=None?

Để tránh đưa một Grammar chưa hợp lệ vào những thuật toán phía sau như chuyển đổi CNF và CYK.

### Câu 9. Làm sao chứng minh T03 không phá vỡ T02?

Sử dụng bộ kiểm thử hồi quy gồm 46 test T02 và 4 test T01.

### Câu 10. Đóng góp chính của T03 là gì?

Chuẩn hóa đầu vào, giữ vị trí lỗi gốc, cung cấp 11 mã lỗi, hỗ trợ JSON và bổ sung 60 unit test.

## 18. Checklist bàn giao

- [x] Chuẩn hóa khoảng trắng.
- [x] Chuẩn hóa mũi tên.
- [x] Chuẩn hóa dấu phân cách.
- [x] Giữ quy ước tên biến và terminal.
- [x] Phân loại lỗi bằng ErrorCode.
- [x] Lưu dòng và cột lỗi.
- [x] Lưu nội dung lỗi gốc.
- [x] Cung cấp thông báo và gợi ý.
- [x] Hỗ trợ JSON serialization.
- [x] Kiểm thử Unicode.
- [x] Kiểm thử lỗi liên tiếp.
- [x] Kiểm thử input rất ngắn.
- [x] Viết 60 unit test T03.
- [x] Chạy kiểm thử hồi quy.
- [x] Soạn tài liệu Markdown.
- [ ] Rà soát Git và staging.
- [ ] Commit và push.
- [ ] GitHub Actions - test.
- [ ] GitHub Actions - docker-build.
- [ ] Pull Request vào develop.
- [ ] Review và merge.

## 19. Minh chứng kiểm thử

Các minh chứng cần bổ sung sau khi hoàn tất bàn giao:

| Minh chứng | Trạng thái |
|---|---|
| Terminal chạy riêng 60 test T03 | Cần lưu log hoặc ảnh |
| Terminal chạy toàn bộ 110 test | Cần lưu log hoặc ảnh |
| Git status và git diff | Chờ rà soát |
| Commit T03 | Chờ thực hiện |
| GitHub Actions - test | Chờ CI |
| GitHub Actions - docker-build | Chờ CI |
| Pull Request T03 | Chờ thực hiện |
| Review và merge | Chờ nhóm trưởng |

## 20. Tài liệu tham khảo

1. Python Software Foundation. Python 3.11 Documentation - dataclasses.
   https://docs.python.org/3.11/library/dataclasses.html

2. Python Software Foundation. Python 3.11 Documentation - enum.
   https://docs.python.org/3.11/library/enum.html

3. Python Software Foundation. Python 3.11 Documentation - json.
   https://docs.python.org/3.11/library/json.html

4. Pytest Documentation.
   https://docs.pytest.org/

5. Tài liệu đóng góp T02 của nhóm.
   docs/contributions/TV5/T02-cfg-parser.md

## 21. Sử dụng công cụ hỗ trợ AI

ChatGPT được sử dụng để hỗ trợ:

- Phân tích yêu cầu nhiệm vụ.
- Đề xuất thiết kế Normalizer và Diagnostics.
- Hỗ trợ xây dựng và giải thích mã nguồn.
- Đề xuất các trường hợp kiểm thử.
- Hỗ trợ xử lý lỗi khi chạy kiểm thử.
- Hỗ trợ soạn tài liệu Markdown.

Thành viên thực hiện chịu trách nhiệm kiểm tra mã nguồn, chạy kiểm thử, xác minh kết quả và thực hiện các thao tác Git.

## 22. Kết luận

T03 nâng cấp khả năng xử lý đầu vào và thông báo lỗi của Parser CFG.

Các chức năng chính đã được triển khai:

- Chuẩn hóa văn bản CFG.
- Ánh xạ vị trí ký tự về văn bản gốc.
- Quản lý 11 mã lỗi.
- Thu thập và sắp xếp diagnostics.
- Hỗ trợ dữ liệu tương thích JSON.
- Bổ sung 60 unit test.
- Duy trì bộ kiểm thử hồi quy T01 và T02.

T03 tạo nền tảng cho việc tích hợp parser với các thuật toán chuyển đổi văn phạm và giao diện người dùng.

Phần triển khai local và kiểm thử đã được xác nhận hoàn thành. Trạng thái bàn giao cuối cùng phụ thuộc vào kết quả GitHub Actions, review và merge vào develop.


<a id="source-04"></a>

## Nguồn 04 - T04 - TV2

- Tài liệu gốc: [T04-remove-epsilon.md](../contributions/TV2/T04-remove-epsilon.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV2/T04-remove-epsilon.md).
- Nhánh chính: `feature/T04-remove-epsilon`.
- PR liên quan: [#5](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/5), [#29](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/29).
- Số dòng nguồn: 456.

# T04 — Tìm biến Nullable và Loại bỏ luật sinh ε (`removeEpsilon`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T04 |
| Người thực hiện | Phạm Đăng Khôi — TV2 |
| Nhóm công việc | Thuật toán cốt lõi (`CFG → CNF`) |
| Hàm chính | `removeEpsilon`, `find_nullable_variables`, `addFreshStart` |
| Nhánh GitHub | `feature/T04-remove-epsilon` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | R05 (chính), đóng góp R10 |
| Thời gian dự kiến | 25/11/2026 – 26/11/2026 |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Tự cài đặt thuật toán tìm tập biến có thể triệt tiêu (**nullable variables**) bằng lặp điểm cố định (*fixed-point iteration*) đến khi tập không đổi.
- Tự cài đặt thuật toán thêm ký hiệu bắt đầu mới (`addFreshStart`) và loại bỏ toàn bộ $\varepsilon$-production (`removeEpsilon`) nhưng bảo toàn chính xác ngôn ngữ $L(G)$, kể cả trường hợp $\varepsilon \in L(G)$.
- Thiết kế cấu trúc log chi tiết (`RemoveEpsilonResult`, `EpsilonStepLog`, `RuleChange`) hỗ trợ trực quan hóa từng bước trên giao diện và chuẩn bị cho module diagnostics ở **T12**.
- Đảm bảo tính **bất biến đầu vào** (*immutability* — không sửa trực tiếp đối tượng `Grammar` gốc) và tính **xác định** (*determinism*).
- Kiểm thử tự động đầy đủ bằng Pytest cho các trường hợp chuẩn, trường hợp phức tạp và trường hợp biên.

### 2.2. Phạm vi

- **Trong phạm vi T04:** Tìm tập biến nullable, tạo ký hiệu bắt đầu mới `S0` không trùng tên khi cần, sinh mọi biến thể luật sinh hợp lệ khi loại bỏ biến nullable, loại bỏ luật trùng, xóa mọi luật sinh $\varepsilon$ không thuộc ngoại lệ `S0 -> ε`, ghi log và cảnh báo.
- **Ngoài phạm vi T04:**
  - Loại bỏ luật sinh đơn vị (*unit productions*, bao gồm self-loop $A \to A$ có thể phát sinh sau khi bỏ nullable) — do TV3 thực hiện ở **T06**.
  - Loại bỏ ký hiệu vô ích (*non-generating* và *unreachable*, kể cả các biến không còn luật sinh sau khi bỏ $\varepsilon$) — do TV5 thực hiện ở **T07**.
  - Thay terminal trong luật dài và binarization — do TV3 thực hiện ở **T08**.
  - Kiểm chứng CNF tổng thể — do TV2 thực hiện ở **T09**.

---

## 3. Cơ sở lý thuyết (R05)

### 3.1. Luật sinh ε và biến Nullable

Cho văn phạm phi ngữ cảnh (CFG) $G = (V, \Sigma, P, S)$ [1], [2]:

- Một **luật sinh $\varepsilon$** ($\varepsilon$-production) là luật sinh có dạng:

$$A \to \varepsilon \quad (A \in V)$$

- Một biến $A \in V$ được gọi là **biến có thể triệt tiêu** (*nullable variable*) nếu tồn tại dẫn xuất không bước hoặc nhiều bước từ $A$ sang chuỗi rỗng:

$$A \Rightarrow_G^* \varepsilon$$

Tập các biến nullable $N \subseteq V$ được đặc trưng đệ quy bởi hai quy tắc [1], [3]:
1. **Cơ sở:** Nếu $A \to \varepsilon \in P$ thì $A \in N$.
2. **Quy nạp:** Nếu $B \to C_1 C_2 \dots C_k \in P$ với mọi $C_i \in N$ ($1 \le i \le k$) thì $B \in N$.

### 3.2. Vai trò trong pipeline chuyển CFG → CNF (liên kết R10)

Theo Định nghĩa dạng chuẩn Chomsky (CNF) [1], [2], mọi luật sinh chỉ được phép có dạng $A \to BC$ ($B, C \in V$) hoặc $A \to a$ ($a \in \Sigma$). Ngoại lệ duy nhất cho phép là $S_0 \to \varepsilon$ khi và chỉ khi:

1. Chuỗi rỗng thuộc ngôn ngữ của văn phạm ($\varepsilon \in L(G)$), và
2. Ký hiệu bắt đầu $S_0$ **không xuất hiện ở vế phải** của bất kỳ luật sinh nào trong $P$.

Trong pipeline chuẩn hóa `CFG → CNF` của dự án, thứ tự thực hiện là:

```text
CFG gốc
  → Bước 1: Thêm ký hiệu bắt đầu mới S0 (khi cần) & Loại bỏ ε-production (T04)
  → Bước 2: Loại bỏ luật sinh đơn vị — unit-closure (T06)
  → Bước 3: Loại bỏ ký hiệu vô ích — generating trước, reachable sau (T07)
  → Bước 4: Thay terminal trong vế phải dài & Binarization (T08)
  → Bước 5: Kiểm chứng dạng chuẩn Chomsky — validateCNF (T09)
```

Loại $\varepsilon$-production **phải đứng trước** bước loại unit production (T06) vì khi bỏ biến nullable trong luật dạng $A \to BC$ (với $C \in N$), ta có thể sinh thêm luật đơn vị mới $A \to B$. Nếu chạy T06 trước T04 thì các luật đơn vị mới này sẽ bị sót lại.

### 3.3. Định lý bảo toàn ngôn ngữ

Theo Định lý 5.3 [2], [3]: với mọi CFG $G = (V, \Sigma, P, S)$, xây dựng $P'$ bằng cách lấy mọi luật $A \to X_1 X_2 \dots X_m \in P$ ($m \ge 1$), sinh mọi luật $A \to \alpha_1 \alpha_2 \dots \alpha_m$ sao cho:
- $\alpha_i = X_i$ nếu $X_i \notin N$,
- $\alpha_i \in \{X_i, \varepsilon\}$ nếu $X_i \in N$,
- Không phải tất cả $\alpha_i$ đều bằng $\varepsilon$ (tức $\alpha_1 \dots \alpha_m \neq \varepsilon$),

thì văn phạm $G'' = (V, \Sigma, P', S)$ không chứa luật sinh $\varepsilon$ và thỏa mãn:

$$L(G'') = L(G) \setminus \{\varepsilon\}$$

Để bảo toàn trọn vẹn $L(G)$ kể cả khi $\varepsilon \in L(G)$ và đồng thời giữ kết quả gọn nhất theo chuẩn **Hopcroft** [2], ta kiểm tra:
- Nếu $S \in N$ **và** $S$ xuất hiện ở vế phải của ít nhất một luật sinh trong $P$: bắt buộc tạo biến bắt đầu mới $S_0 \notin V \cup \Sigma$, thêm $S_0 \to S \mid \varepsilon$, xóa các luật $\varepsilon$ cũ.
- Nếu $S \in N$ nhưng $S$ **không** xuất hiện ở vế phải: không cần tạo $S_0$, giữ (hoặc bổ sung) trực tiếp luật $S \to \varepsilon$.
- Nếu $S \notin N$: không cần tạo $S_0$ ngay cả khi $S$ xuất hiện ở vế phải.

Khi đó $L(G') = L(G)$ trong mọi trường hợp và hoàn toàn khớp chuẩn kiểm chứng CNF của Hopcroft [2].

---

## 4. Mô hình dữ liệu và Input/Output

### 4.1. Input và Output

- **Input:** `grammar: Grammar` định nghĩa tại `app/models/grammar.py` với 4 thành phần `variables: set[str]`, `terminals: set[str]`, `productions: dict[str, set[tuple[str, ...]]]`, `start_symbol: str` và hằng số `EPSILON = ()`.
- **Output:** Đối tượng `RemoveEpsilonResult`:

| Thành phần | Kiểu dữ liệu | Ý nghĩa |
|---|---|---|
| `grammar` | `Grammar` | Văn phạm mới sau khi loại bỏ $\varepsilon$-production (độc lập với input) |
| `nullable_variables` | `set[str]` | Tập tất cả biến $A$ thỏa $A \Rightarrow^* \varepsilon$ |
| `log` | `EpsilonStepLog` | Nhật ký chi tiết phục vụ hiển thị, chẩn đoán (T12) và kiểm thử |

### 4.2. Cấu trúc log (`EpsilonStepLog` và `RuleChange`)

| Trường của `EpsilonStepLog` | Kiểu dữ liệu | Mô tả |
|---|---|---|
| `step` | `str` | Định danh bước (`"remove_epsilon"`) |
| `nullable_variables` | `list[str]` | Danh sách biến nullable đã sắp xếp |
| `nullable_iterations` | `list[list[str]]` | Biến nullable mới phát hiện ở từng vòng lặp điểm cố định |
| `fresh_start_created` | `bool` | Có tạo ký hiệu bắt đầu mới hay không |
| `old_start_symbol` | `str` | Ký hiệu bắt đầu trước chuyển đổi |
| `new_start_symbol` | `str` | Ký hiệu bắt đầu sau chuyển đổi (`S0`, `S1`, ... hoặc giữ nguyên) |
| `fresh_start_reason` | `str \| None` | Lý do tạo ký hiệu bắt đầu mới |
| `preserves_epsilon` | `bool` | `True` khi giữ `S_new -> ε` (`S0 -> ε` hoặc `S -> ε`) vì $\varepsilon \in L(G)$ |
| `rule_count_before` / `rule_count_after` | `int` | Tổng số luật sinh trước và sau bước chuyển đổi |
| `added_rules` / `removed_rules` | `list[RuleChange]` | Danh sách luật thêm/xóa kèm lý do chi tiết |
| `warnings` | `list[str]` | Cảnh báo biên (grammar rỗng, biến hết luật sinh sau khi bỏ $\varepsilon$, ...) |

Cả `RemoveEpsilonResult`, `EpsilonStepLog` và `RuleChange` đều có phương thức `to_dict()` trả về dữ liệu tương thích JSON và được sắp xếp nhất quán (*deterministic*).

---

## 5. Thiết kế thuật toán và Pseudocode

### 5.1. Thuật toán 1 — Tìm tập biến Nullable (`find_nullable_variables`)

```text
ALGORITHM FindNullableVariables(G = (V, Σ, P, S)):
    nullable ← ∅
    iterations ← []

    LOOP:
        newly_nullable ← ∅
        FOR each A ∈ sorted(keys(P)):
            IF A ∈ nullable:
                CONTINUE
            FOR each rhs ∈ P[A]:
                // Với rhs = () (tức ε), điều kiện ∀ X ∈ rhs đúng tầm thường
                IF ∀ X ∈ rhs: X ∈ nullable:
                    newly_nullable ← newly_nullable ∪ {A}
                    BREAK

        IF newly_nullable = ∅:
            BREAK

        nullable ← nullable ∪ newly_nullable
        APPEND sorted(newly_nullable) TO iterations

    RETURN (nullable, iterations)
```

> **Ghi chú cài đặt:** Việc gom `newly_nullable` theo từng lượt đồng bộ (cập nhật `nullable` sau khi duyệt hết toàn bộ biến trong lượt) đảm bảo `nullable_iterations` luôn xác định (*deterministic*), không phụ thuộc thứ tự hash của `dict`/`set` trong Python.

### 5.2. Thuật toán 2 — Sinh ký hiệu bắt đầu mới (`generate_fresh_start_symbol` / `addFreshStart`)

```text
ALGORITHM GenerateFreshStartSymbol(existing_symbols, base = "S"):
    index ← 0
    WHILE TRUE:
        candidate ← base + str(index)      // S0, S1, S2, ...
        IF candidate ∉ existing_symbols:
            RETURN candidate
        index ← index + 1
```

Tên sinh ra (`S0`, `S1`, `S2`, ...) luôn khớp tuyệt đối với quy ước biểu thức chính quy biến `[A-Z][0-9]*'*` trong `app/services/tokenizer.py`.

### 5.3. Thuật toán 3 — Loại bỏ luật sinh ε (`removeEpsilon`)

```text
ALGORITHM RemoveEpsilon(G = (V, Σ, P, S)):
    IF |P| = 0:
        RETURN (copy(G), ∅, log_with_warning("Văn phạm rỗng"))

    (nullable, iterations) ← FindNullableVariables(G)

    start_is_nullable ← (S ∈ nullable)
    start_on_rhs ← (∃ (A → α) ∈ P sao cho S ∈ α)
    need_fresh_start ← start_is_nullable AND start_on_rhs
    keep_start_eps ← start_is_nullable AND (NOT need_fresh_start) AND (S → ε ∈ P)

    IF need_fresh_start:
        S_new ← GenerateFreshStartSymbol(V ∪ Σ)
    ELSE:
        S_new ← S

    G' ← Grammar(V' = copy(V), Σ' = copy(Σ), P' = ∅, start = S_new)
    IF need_fresh_start:
        V' ← V' ∪ {S_new}

    FOR each A ∈ sorted(keys(P)):
        FOR each rhs ∈ sorted(P[A]):
            IF rhs = ε:
                IF A = S AND keep_start_eps:
                    ADD (S → ε) TO P'
                    CONTINUE
                LOG removed (A → ε)
                CONTINUE

            ADD (A → rhs) TO P'
            nullable_positions ← [i | 0 ≤ i < |rhs| và rhs[i] ∈ nullable]
            k ← |nullable_positions|

            FOR mask FROM 1 TO (2^k - 1):
                omitted ← { nullable_positions[b] | bit b của mask = 1 }
                variant ← (rhs[i] | 0 ≤ i < |rhs| và i ∉ omitted)
                IF variant = ε:
                    CONTINUE
                ADD (A → variant) TO P'        // set tự động loại luật trùng
                IF variant ∉ P[A] và (A, variant) chưa log:
                    LOG added (A → variant) kèm tên biến đã bỏ

    IF need_fresh_start:
        ADD (S_new → S) TO P'
        LOG added (S_new → S)
    IF start_is_nullable AND NOT keep_start_eps:
        ADD (S_new → ε) TO P'
        LOG added (S_new → ε)

    RETURN RemoveEpsilonResult(G', nullable, log)
```

---

## 6. Chứng minh điều kiện dừng và tính đúng đắn

### 6.1. Điều kiện dừng

1. **Vòng lặp `FindNullableVariables`:**
   - Gọi $N_t$ là tập `nullable` sau lần lặp thứ $t$ ($N_0 = \emptyset$).
   - Nếu vòng lặp chưa dừng ở lần $t + 1$ thì `newly_nullable` $\neq \emptyset$ và `newly_nullable` $\cap N_t = \emptyset$, do đó:
     $$|N_{t+1}| \ge |N_t| + 1$$
   - Vì $N_t \subseteq V$ và tập biến $V$ hữu hạn ($|V| < \infty$), số lần lặp bị chặn trên chặt bởi $|V| + 1$.
   - Ngay cả khi văn phạm chứa chu trình biến (ví dụ $A \to B, B \to A$ hoặc $A \to B, B \to A \mid \varepsilon$), thuật toán vẫn dừng chắc chắn vì mỗi biến chỉ được thêm vào `nullable` tối đa 1 lần.
2. **Vòng lặp `GenerateFreshStartSymbol`:** Tập `existing_symbols` $= V \cup \Sigma$ hữu hạn, nên sau tối đa $|V| + |\Sigma| + 1$ lần thử chỉ số `index`, chắc chắn tìm được ứng viên `S{index}` chưa tồn tại.
3. **Vòng lặp sinh tổ hợp `mask`:** Mỗi luật $A \to \alpha$ có độ dài hữu hạn $|\alpha|$, số vị trí nullable $k \le |\alpha|$ hữu hạn, nên duyệt `mask` từ $1$ đến $2^k - 1$ luôn kết thúc sau hữu hạn bước.

### 6.2. Tính đúng đắn và bảo toàn ngôn ngữ

- **Không còn $\varepsilon$-production sai quy tắc:** Mọi luật $A \to \varepsilon$ vi phạm đều bị loại bỏ và mọi biến thể `variant == EPSILON` đều bị lọc bỏ. Ngoại lệ duy nhất có thể tồn tại là $S_{\text{new}} \to \varepsilon$ khi $S \in N$; khi đó hoặc $S$ vốn không xuất hiện ở vế phải (giữ $S_{\text{new}} = S$), hoặc $S$ có ở vế phải nên đã tách sang biến mới $S_{\text{new}} = S_0$ không xuất hiện ở bất kỳ vế phải nào.
- **Bảo toàn mọi chuỗi khác rỗng ($w \in L(G) \setminus \{\varepsilon\} \iff w \in L(G') \setminus \{\varepsilon\}$):** Theo Định lý 5.3 [2], [3], mọi dẫn xuất trong $G$ có sử dụng các biến nullable triệt tiêu thành $\varepsilon$ đều tương ứng trực tiếp với một dẫn xuất trong $G'$ dùng luật biến thể đã bỏ các vị trí nullable đó, và ngược lại.
- **Bảo toàn chuỗi rỗng ($\varepsilon \in L(G) \iff \varepsilon \in L(G')$):** $\varepsilon \in L(G) \iff S \Rightarrow_G^* \varepsilon \iff S \in N \iff (S_{\text{new}} \to \varepsilon) \in P' \iff \varepsilon \in L(G')$.

---

## 7. Phân tích độ phức tạp

Gọi $|V|$ là số biến, $|P|$ là tổng số luật sinh, $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải của văn phạm, và $k = \max_{(A \to \alpha) \in P} |\{i \mid \alpha_i \in N\}|$ là số lần xuất hiện biến nullable tối đa trên một vế phải.

| Thành phần | Độ phức tạp thời gian | Độ phức tạp bộ nhớ | Giải thích |
|---|---|---|---|
| `find_nullable_variables` | $O(|V| \cdot (|P| + L))$ | $O(|V|)$ | Tối đa $|V| + 1$ vòng lặp, mỗi vòng duyệt qua các luật sinh và kiểm tra ký hiệu vế phải |
| Kiểm tra `S` ở RHS & `generate_fresh_start_symbol` | $O(L + |V| + |\Sigma|)$ | $O(|V| + |\Sigma|)$ | Quét một lượt các vế phải và tìm chỉ số trống |
| Sinh biến thể tổ hợp & loại trùng | $O\left(\sum_{p \in P} |\alpha_p| \cdot 2^{k_p}\right) = O(|P| \cdot m \cdot 2^k)$ | $O(|P| \cdot 2^k)$ | Với mỗi luật có $k_p$ biến nullable ở vế phải, sinh tối đa $2^{k_p} - 1$ biến thể (với $m = \max |\alpha_p|$) |
| Sắp xếp log (deterministic) | $O(|P'| \log |P'|)$ | $O(|P'|)$ | Với $|P'|$ là số luật sau chuyển đổi |
| **Tổng cộng** | **$O(|V| \cdot L + |P| \cdot m \cdot 2^k)$** | **$O(|V| + |\Sigma| + |P| \cdot 2^k)$** | **Trường hợp xấu nhất phụ thuộc lũy thừa $2^k$ theo số biến nullable trên cùng một vế phải** |

> **Nhận xét về giới hạn lý thuyết:** Khi một luật sinh có rất nhiều biến nullable đứng cùng vế phải (ví dụ $S \to A_1 A_2 \dots A_k$ với $k$ lớn), số luật sinh mới có thể tăng theo hàm mũ $2^k - 1$. Trong thực tế với các văn phạm chuẩn và bài toán dạy học, $k$ thường nhỏ ($k \le 5$), nhưng đây là bản chất toán học của bước loại bỏ $\varepsilon$-production cần lưu ý khi phân tích hiệu năng (T23).

---

## 8. Ví dụ Input và Output thực tế

Xét **Thí dụ 5.10** trong tài liệu môn học [3]:

### Input

```text
S -> AB
A -> aA | ε
B -> bB | ε
```

### Quá trình thực hiện

1. **Tìm tập `nullable`:**
   - Vòng 1: `A -> ε`, `B -> ε` $\implies$ `newly_nullable = ["A", "B"]`.
   - Vòng 2: `S -> AB` (cả `A`, `B` đều nullable) $\implies$ `newly_nullable = ["S"]`.
   - Vòng 3: Không thêm biến mới $\implies$ dừng. Kết quả `nullable = {"A", "B", "S"}`.
2. **Kiểm tra điều kiện sinh `S0` (chuẩn Hopcroft):** `S ∈ nullable` nhưng `S` **không** xuất hiện ở vế phải luật nào $\implies$ không cần tạo `S0`, giữ nguyên ký hiệu bắt đầu `S` và bổ sung trực tiếp `S -> ε`.
3. **Sinh biến thể và loại luật $\varepsilon$:**
   - `S -> AB` $\implies$ `S -> AB | A | B | ε`.
   - `A -> aA | ε` $\implies$ `A -> aA | a` (xóa `A -> ε`).
   - `B -> bB | ε` $\implies$ `B -> bB | b` (xóa `B -> ε`).

### Output JSON thực tế từ `removeEpsilon(grammar).to_dict()`

```json
{
  "grammar": {
    "variables": ["A", "B", "S"],
    "terminals": ["a", "b"],
    "productions": {
      "A": [["a"], ["a", "A"]],
      "B": [["b"], ["b", "B"]],
      "S": [[], ["A"], ["A", "B"], ["B"]]
    },
    "start_symbol": "S"
  },
  "nullable_variables": ["A", "B", "S"],
  "log": {
    "step": "remove_epsilon",
    "nullable_variables": ["A", "B", "S"],
    "nullable_iterations": [["A", "B"], ["S"]],
    "fresh_start_created": false,
    "old_start_symbol": "S",
    "new_start_symbol": "S",
    "fresh_start_reason": null,
    "preserves_epsilon": true,
    "rule_count_before": 5,
    "rule_count_after": 8,
    "added_rules": [
      { "action": "added", "lhs": "A", "rhs": ["a"], "rule": "A -> a", "reason": "Sinh từ A -> a A khi loại bỏ biến nullable (A)." },
      { "action": "added", "lhs": "B", "rhs": ["b"], "rule": "B -> b", "reason": "Sinh từ B -> b B khi loại bỏ biến nullable (B)." },
      { "action": "added", "lhs": "S", "rhs": [], "rule": "S -> ε", "reason": "Thêm S -> ε để bảo toàn chuỗi rỗng ε ∈ L(G) (không cần tạo biến bắt đầu mới vì S không xuất hiện ở vế phải)." },
      { "action": "added", "lhs": "S", "rhs": ["A"], "rule": "S -> A", "reason": "Sinh từ S -> A B khi loại bỏ biến nullable (B)." },
      { "action": "added", "lhs": "S", "rhs": ["B"], "rule": "S -> B", "reason": "Sinh từ S -> A B khi loại bỏ biến nullable (A)." }
    ],
    "removed_rules": [
      { "action": "removed", "lhs": "A", "rhs": [], "rule": "A -> ε", "reason": "Loại bỏ luật sinh ε: A -> ε" },
      { "action": "removed", "lhs": "B", "rhs": [], "rule": "B -> ε", "reason": "Loại bỏ luật sinh ε: B -> ε" }
    ],
    "warnings": []
  }
}
```

---

## 9. Cấu trúc mã nguồn liên quan

| File | Trạng thái | Chức năng |
|---|---|---|
| `app/algorithms/cnf/remove_epsilon.py` | Tạo mới | Cài đặt `find_nullable_variables`, `generate_fresh_start_symbol`, `addFreshStart`, `removeEpsilon` và các dataclass log |
| `app/algorithms/cnf/__init__.py` | Cập nhật | Re-export API công khai của module loại bỏ $\varepsilon$ |
| `tests/test_remove_epsilon.py` | Tạo mới | Bộ 52 unit test tự động cho T04 |
| `docs/contributions/TV2/T04-remove-epsilon.md` | Tạo mới | Tài liệu đóng góp kỹ thuật phục vụ R05, R10 và bảo vệ |

---

## 10. Kiểm thử và kết quả thực tế

### 10.1. Môi trường kiểm thử

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`
- Môi trường ảo: `.venv` cài theo `requirements.txt`

### 10.2. Lệnh chạy kiểm thử

```powershell
# Chạy riêng bộ test T04
.venv\Scripts\python -m pytest tests/test_remove_epsilon.py -v

# Chạy toàn bộ bộ test dự án
.venv\Scripts\python -m pytest -v
```

### 10.3. Bảng tổng hợp kết quả

| Nhóm kiểm thử | Số test | PASS | FAIL |
|---|---:|---:|---:|
| Tìm tập biến nullable (`find_nullable_variables`) | 10 | 10 | 0 |
| Sinh tên & `addFreshStart` | 8 | 8 | 0 |
| Loại $\varepsilon$-production & tổ hợp (`removeEpsilon`) | 9 | 9 | 0 |
| Tạo `S0` mới & bảo toàn chuỗi rỗng | 5 | 5 | 0 |
| Trường hợp biên, bất biến, determinism & log | 12 | 12 | 0 |
| Đối chiếu bảo toàn ngôn ngữ $L(G') = L(G)$ (BFS) & lặp lần 2 | 8 | 8 | 0 |
| **Tổng riêng T04 (`tests/test_remove_epsilon.py`)** | **52** | **52** | **0** |
| T01 Flask skeleton (`tests/test_app.py`) | 4 | 4 | 0 |
| T02 Parser CFG (`tests/test_parser.py`) | 46 | 46 | 0 |
| **Tổng toàn dự án** | **102** | **102** | **0** |

> *Ghi chú:* Tổng 102 test là số liệu tại thời điểm merge T04 (PR #5: T01 + T02 + T04). Thời gian chạy phụ thuộc cấu hình máy và môi trường Python.

### 10.4. Các trường hợp biên đã kiểm chứng

| Trường hợp biên | Hành vi mong đợi & kết quả thực tế |
|---|---|
| Nhiều biến nullable liên tiếp (`S -> AAA`, `A -> a \| ε`) | Sinh đủ `AAA`, `AA`, `A`, không trùng luật và không trùng log `added_rules` (PASS) |
| Nullable gián tiếp nhiều tầng (`S -> AB`, `A -> C`, `C -> ε`, ...) | Lặp điểm cố định hội tụ đúng từng tầng `nullable_iterations` (PASS) |
| Chu trình có $\varepsilon$ (`A -> B`, `B -> A \| ε`) & không có $\varepsilon$ (`A -> B`, `B -> A`) | Dừng sau hữu hạn vòng lặp, không lặp vô hạn (PASS) |
| `S` sinh $\varepsilon$ và xuất hiện ở vế phải (`S -> aSb \| ε`) | Tạo `S0 -> S \| ε`, `S -> aSb \| ab`, `S0` không ở vế phải (PASS) |
| `S` không sinh $\varepsilon$ nhưng xuất hiện ở vế phải (`S -> aS \| a`) | Giữ nguyên `S`, **không** tạo `S0` theo chuẩn Hopcroft (PASS) |
| `S` sinh $\varepsilon$ nhưng không ở vế phải (`S -> aA \| ε`, `S -> AB`) | Giữ/thêm trực tiếp `S -> ε`, **không** tạo `S0` (PASS) |
| Tên `S0` đã tồn tại trong `V` khi cần `S0` (`S -> S0 S \| ε`, `S0 -> a`) | Tự động sinh `S1` không trùng tên và khớp regex biến tokenizer (PASS) |
| Văn phạm chỉ sinh chuỗi rỗng (`S -> ε`) | Giữ nguyên `S -> ε`, không tạo `S0` thừa (PASS) |
| Văn phạm rỗng (`Grammar()`) | Không crash, trả bản sao mới kèm cảnh báo rõ ràng (PASS) |
| Văn phạm không có $\varepsilon$ và `S` không ở vế phải | Giữ nguyên tập luật, không sinh `S0` thừa (PASS) |
| Đầu vào sai kiểu (`None`, `str`, `int`, `list`) | Ném `TypeError` rõ ràng (PASS) |
| Bất biến đầu vào (*Immutability*) | Snapshot `deepcopy` của `Grammar` trước/sau không đổi 100% (PASS) |
| Tính xác định (*Determinism*) | Chạy nhiều lần trả về cùng JSON `to_dict()` (PASS) |

---

## 11. Hạn chế hiện tại và hướng phát triển

### 11.1. Hạn chế

- **Bùng nổ tổ hợp luật sinh $O(2^k)$:** Nếu một vế phải chứa quá nhiều biến nullable đồng thời, số biến thể sinh ra tăng theo hàm mũ.
- **Chưa loại unit production và ký hiệu vô ích trong cùng bước:** Một số luật đơn vị (kể cả self-loop như $A \to A$ từ $A \to SA$ trong Bài tập 5.10) hoặc biến không còn luật sinh (như `A` trong `A -> ε`) vẫn tồn tại sau T04 và cần **T06 (`removeUnit`)** và **T07 (`removeUseless`)** dọn sạch ở các bước tiếp theo.
- **Chưa tích hợp vào endpoint Flask:** Endpoint `/api/normalize` và pipeline hợp nhất sẽ được nối ở các task sau (T12, T21A).

### 11.2. Hướng phát triển

- Mở rộng ma trận kiểm thử tích hợp Parser + `removeEpsilon` trong **T05**.
- Xây dựng bộ kiểm chứng dạng chuẩn `validateCNF` ở **T09**.
- Chuẩn hóa lớp trace/diagnostics chung cho toàn bộ pipeline `CFG → CNF` và bộ test bất biến input tổng quát ở **T12**.

---

## 12. Nội dung cần nắm khi bảo vệ cá nhân (TV2)

1. Định nghĩa biến **nullable** ($A \Rightarrow^* \varepsilon$) và phân biệt với luật sinh $\varepsilon$ trực tiếp ($A \to \varepsilon$).
2. Cách hoạt động của **lặp điểm cố định** và chứng minh điều kiện dừng sau tối đa $|V| + 1$ vòng lặp (đặc biệt khi văn phạm có chu trình $A \to B \to A$).
3. Cách dùng bitmask `1 .. (2^k - 1)` để sinh đủ mọi biến thể khi bỏ các tập con biến nullable và lý do bỏ tổ hợp rỗng `()`.
4. Vì sao theo chuẩn Hopcroft chỉ cần tạo ký hiệu bắt đầu mới `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, còn khi $S$ không xuất hiện ở vế phải thì có thể giữ trực tiếp $S \to \varepsilon$ mà vẫn hợp lệ CNF.
5. Cách tránh trùng tên biến khi `S0` đã tồn tại và đảm bảo tương thích với quy ước tokenizer `[A-Z][0-9]*'*`.
6. Lý do thứ tự pipeline phải đặt `removeEpsilon` (T04) **trước** `removeUnit` (T06) và `removeUseless` (T07).
7. Độ phức tạp thời gian/bộ nhớ, đặc biệt trường hợp xấu nhất $O(|P| \cdot m \cdot 2^k)$.
8. Lý do cần bảo đảm tính bất biến đầu vào (*immutability*) và tính xác định (*determinism*) cho pipeline và test.

---

## 13. Minh chứng

- [x] Link Pull Request nhánh `feature/T04-remove-epsilon` vào `develop` (đã merge): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/5
- [x] Ảnh chụp kết quả chạy riêng T04 (`pytest tests/test_remove_epsilon.py -v` - **52 passed**):

  ![T04 task tests passed](../contributions/TV2/evidence/T04/t04-task-tests-passed.png)

- [ ] Ảnh chụp kết quả chạy toàn dự án (`pytest -v`): `evidence/T04/t04-all-tests-passed.png`.
- [ ] Ảnh xác nhận 2 job GitHub Actions (`CI / test` và `CI / docker-build`) xanh: `evidence/T04/t04-ci-green.png`.

---

## 14. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages — Simplification of CFGs).
3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).

---

## 15. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ lập trình trong quá trình thiết kế cấu trúc log, rà soát các trường hợp biên, gợi ý kịch bản unit test và hoàn thiện bố cục tài liệu Markdown.
- **Phần tự kiểm chứng:** Toàn bộ thuật toán `find_nullable_variables`, `addFreshStart`, `removeEpsilon` được đối chiếu trực tiếp với Định lý 5.3 trong giáo trình môn học, chạy kiểm thử tự động trên 52 unit test (102 test toàn dự án đều PASS), bao gồm đối chiếu bảo toàn ngôn ngữ trên các ví dụ giáo trình và slide bài giảng. Thành viên TV2 nắm rõ từng dòng mã và chịu trách nhiệm giải thích khi bảo vệ.


<a id="source-05"></a>

## Nguồn 05 - T05 - TV2

- Tài liệu gốc: [T05-test-parser-epsilon.md](../contributions/TV2/T05-test-parser-epsilon.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV2/T05-test-parser-epsilon.md).
- Nhánh chính: `feature/T05-test-parser-epsilon`.
- PR liên quan: [#6](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/6), [#8](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/8).
- Số dòng nguồn: 236.

# T05 — Kiểm thử Parser CFG và Loại bỏ ε-production (`test_parser_epsilon.py`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T05 |
| Người thực hiện | Phạm Đăng Khôi — TV2 |
| Nhóm công việc | Kiểm thử (`Kiểm thử & đánh giá`) |
| Nhánh GitHub | `feature/T05-test-parser-epsilon` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | **R19** (TV2 tổng hợp phần CFG/CNF cùng T15 của TV1) |
| Thời gian dự kiến | 27/11/2026 |
| Đầu ra | `tests/test_parser_epsilon.py`, bảng ma trận kiểm thử, báo cáo phân tích lỗi/hạn chế và file `.md` |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Lập **ma trận kiểm thử đầy đủ** cho Parser CFG (T02/T03) và bước loại bỏ $\varepsilon$-production (T04) theo 3 nhóm bắt buộc của rubric: **Hợp lệ**, **Không hợp lệ** và **Biên**.
- Viết bộ unit test và integration test tự động bao phủ toàn bộ yêu cầu checklist T05:
  - $\varepsilon$ trực tiếp, $\varepsilon$ gián tiếp nhiều tầng, chuỗi biến nullable liên tiếp, chu trình biến.
  - Bảo toàn $S \to \varepsilon$ khi $\varepsilon \in L(G)$ và chỉ tạo ký hiệu bắt đầu mới `S0` (tự tăng `S1`, `S2`... khi trùng tên) theo chuẩn Hopcroft khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải.
  - Terminal nhiều ký tự `id`/`num`, lỗi parser theo dòng/cột gốc, đủ 11 mã lỗi `ErrorCode`, luật trùng, dòng rỗng và ký hiệu lạ.
- Kiểm chứng luồng tích hợp đầu–cuối `parseGrammar → removeEpsilon` (tương đương định dạng nhập, round-trip serialize quay lại parser, bất biến đầu vào, tính xác định và bảo toàn ngôn ngữ $L(G') = L(G)$).
- Đảm bảo **toàn bộ bộ test dự án chạy được bằng một lệnh duy nhất** (`python -m pytest -v`).
- Ghi nhận rõ `Expected / Actual / Pass-Fail` và **phân tích sâu các lỗi tiềm ẩn, hành vi biên và hạn chế hiện tại** để phục vụ đánh giá và bảo vệ.

### 2.2. Phạm vi

- **Trong phạm vi T05:** Thiết kế ma trận kiểm thử, cài đặt file `tests/test_parser_epsilon.py`, chạy kiểm thử hồi quy toàn dự án và lập báo cáo phân tích lỗi/hạn chế.
- **Ngoài phạm vi T05:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (các module T02/T03/T04 trên `develop` giữ nguyên ổn định); các bước loại unit (T06), loại useless (T07), thay terminal/binarization (T08) và tích hợp test CNF toàn pipeline (T15) sẽ được kết hợp khi tổng hợp mục báo cáo **R19**.

---

## 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)

Để không chỉ đếm số test pass mà chứng minh được *vì sao kết quả đúng*, T05 áp dụng 4 nguyên tắc xác định kết quả mong đợi (*Test Oracle*):

1. **Đối chiếu trực tiếp đặc tả & Định lý lý thuyết:**
   - Parser: đối chiếu quy ước token trong `app/services/tokenizer.py` (`VARIABLE: [A-Z][0-9]*'*`, `TERMINAL: id|num|[a-z0-9]`, `ARROW`, `PIPE`, `EPSILON`), quy ước chuẩn hóa `normalizer.py` và 11 mã lỗi `ErrorCode` trong `diagnostics.py`.
   - `removeEpsilon`: đối chiếu Định lý 5.3 [1], [2], [3] (tập biến nullable, tổ hợp $2^k - 1$, điều kiện tạo `S0` và bảo toàn $\varepsilon$).
2. **Kiểm chứng hậu điều kiện bất biến (*Postcondition Invariants*):** Hàm `_assert_epsilon_invariants` kiểm tra tự động sau mỗi ca test `removeEpsilon`:
   - Không tồn tại luật $A \to \varepsilon$ cho bất kỳ $A \neq S_{\text{new}}$ nào.
   - Nếu tồn tại $S_{\text{new}} \to \varepsilon$ thì bắt buộc $S_{\text{old}} \in \text{nullable}$, `log.preserves_epsilon == True`, và $S_{\text{new}}$ **không xuất hiện** ở vế phải của bất kỳ luật nào.
3. **Đối chứng bảo toàn ngôn ngữ tự động bằng BFS:** Hàm `_derive_bounded_language` dùng tìm kiếm theo chiều rộng (BFS) theo dẫn xuất trái nhất để sinh tập mọi chuỗi terminal độ dài $\le 4$ (kể cả `()` cho $\varepsilon$ và các token `id`, `num`) từ cả CFG gốc $G$ lẫn CFG sau xử lý $G'$, khẳng định `orig_lang == new_lang`.
4. **Kiểm chứng khép kín (*Round-trip*), bất biến & tính xác định:**
   - Serialize `result.grammar` về lại văn bản CFG rồi gọi `parseGrammar` để chứng minh đầu ra của T04 tương thích 100% với cú pháp của T02/T03.
   - Chụp `copy.deepcopy(grammar)` trước/sau để chứng minh không có *mutation*.
   - Chạy lặp 5 lần để khẳng định đầu ra JSON hoàn toàn xác định (*deterministic*).

---

## 4. Ma trận kiểm thử chi tiết (Expected / Actual / Pass–Fail)

Toàn bộ ma trận gồm **46 hạng mục Test Case (`TC-PV01..10`, `TC-PI01..15`, `TC-RE01..13`, `TC-IN01..08`)**, khi triển khai với `@pytest.mark.parametrize` tạo thành **80 ca kiểm thử tự động** trong `tests/test_parser_epsilon.py`.

### 4.1. Nhóm A — Parser CFG: Hợp lệ & Biên hợp lệ (`TestParserValidMatrix` — 10 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-PV01` | Hợp lệ / Biên | Nhiều dòng cùng biến + luật trùng: `S -> id \| id`, `S -> num \| ε`, `S -> id \| ε` | `success=True`, gộp còn 3 luật duy nhất `{("id",), ("num",), ()}` | Đúng 3 luật, không trùng lặp | **PASS** |
| `TC-PV02` | Hợp lệ | Terminal `id`/`num` xen biến: `S -> A id B num`, `A -> id`, `B -> num` | `terminals={"id", "num"}`, RHS `("A", "id", "B", "num")` | Khớp hoàn toàn | **PASS** |
| `TC-PV03` | Biên | Tách tham lam `S -> idnum \| mid \| AidB` vs cách `S -> i d \| n u m` | Tham lam tách `("id","num")`, `("m","id")`, `("A","id","B")`; có cách tách từng ký tự đơn | Khớp hoàn toàn (ghi nhận hạn chế ở Mục 6) | **PASS** |
| `TC-PV04` | Hợp lệ | Terminal chữ số `0`, `1` và biến phức hợp `S0`, `A1'`, `B2''` | `variables={"S0","A1'","B2''"}`, `terminals={"0","1"}`, `start="S0"` | Khớp hoàn toàn | **PASS** |
| `TC-PV05` | Biên | Dòng rỗng xen kẽ và xuống dòng LF (`\n`), CRLF (`\r\n`), CR (`\r`) | Cả 3 kiểu cho `Grammar.to_dict()` y hệt nhau | Trùng khớp 100% | **PASS** |
| `TC-PV06` | Hợp lệ | Chuẩn hóa `→`, `｜`, `\t`, NBSP (`\u00a0`) so với ASCII chuẩn | `to_dict()` bằng nhau giữa bản Unicode và bản ASCII | Trùng khớp 100% | **PASS** |
| `TC-PV07` | Biên | Có dòng rỗng đầu file: `\n   \nE -> id\nS -> num` | `start_symbol` mặc định là biến vế trái hợp lệ đầu tiên `"E"` | `start_symbol == "E"` | **PASS** |
| `TC-PV08` | Biên | Truyền `start_symbol="  A  "` có khoảng trắng bao quanh | Tự `.strip()`, `success=True`, `start_symbol == "A"` | `start_symbol == "A"` | **PASS** |
| `TC-PV09` | Hợp lệ | Tham chiếu tiến & đệ quy tương hỗ `S -> B`, `B -> A`, `A -> S \| id` | Không báo lỗi biến chưa khai báo, `production_count() == 4` | `success=True`, 4 luật | **PASS** |
| `TC-PV10` | Biên | Biên quy ước regex biến: `S -> A'1`, `A' -> id` | Tách thành biến `A'` + terminal `1` (`("A'", "1")`) | Khớp hoàn toàn (ghi nhận ở Mục 6) | **PASS** |

### 4.2. Nhóm B — Parser CFG: Không hợp lệ & Lỗi theo dòng (`TestParserInvalidMatrix` — 42 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-PI01` | Không hợp lệ / Biên | Input rỗng / chỉ khoảng trắng (`""`, `"   "`, `"\t\r\n"`, `"\n\n"`) | `success=False`, `grammar=None`, `EMPTY_INPUT` ở dòng 1 | 4/4 biến thể đúng | **PASS** |
| `TC-PI02` | Không hợp lệ / Biên | Input sai kiểu (`None`, `123`, `["S -> a"]`, `{"S": "a"}`) | `INVALID_INPUT_TYPE`, không crash | 4/4 biến thể đúng | **PASS** |
| `TC-PI03` | Không hợp lệ | Thiếu mũi tên dòng 2: `S -> a\nA b` | `MISSING_ARROW`, `line=2`, `content="A b"` | Đúng dòng 2 và mã lỗi | **PASS** |
| `TC-PI04` | Không hợp lệ / Biên | Thừa mũi tên có Unicode & space: `"  S  →  A  →  a"` | `MULTIPLE_ARROWS`, `line=1`, `column=12` (cột gốc) | Đúng cột gốc `12` | **PASS** |
| `TC-PI05` | Không hợp lệ | 5 dạng vế trái sai (`a -> b`, `id -> a`, `AB -> a`, `-> a`, `ε -> a`) | `INVALID_LHS` cho cả 5 trường hợp | 5/5 biến thể đúng | **PASS** |
| `TC-PI06` | Không hợp lệ | Vế phải rỗng (`S ->`, `S →   `) | `EMPTY_RHS` | 2/2 biến thể đúng | **PASS** |
| `TC-PI07` | Không hợp lệ / Biên | Production rỗng (`\| a`, `a \|`, `a \|\| b`, `a ｜ ｜ b`, `\| a \|`) | `EMPTY_PRODUCTION` (riêng `\| a \|` trả đủ 2 lỗi) | 5/5 biến thể đúng | **PASS** |
| `TC-PI08` | Không hợp lệ | `ε` không đứng riêng (`aε`, `εa`, `A ε B`, `ε ε`) | `INVALID_EPSILON` cho cả 4 trường hợp | 4/4 biến thể đúng | **PASS** |
| `TC-PI09` | Không hợp lệ / Biên | Ký hiệu lạ chưa hỗ trợ (`@`, `#`, `$`, `%`, `!`, `[`, `λ`) *(cập nhật sau bản fix hỗ trợ toán tử `+ - * / ( )`)* | `INVALID_SYMBOL`, kèm thông điệp chứa ký hiệu và gợi ý sửa | 7/7 biến thể đúng | **PASS** |
| `TC-PI10` | Không hợp lệ | Biến chưa khai báo lặp nhiều chỗ (`S -> B B\nA -> B`) | 3 lỗi `UNDEFINED_VARIABLE` tại `(1,6)`, `(1,8)`, `(2,6)` | Khớp chính xác 3 tọa độ | **PASS** |
| `TC-PI11` | Biên (lỗi dây chuyền) | Dòng khai báo hỏng cú pháp: `S -> A\nA -> @` | Ghi nhận 2 lỗi: `(1, UNDEFINED_VARIABLE)` và `(2, INVALID_SYMBOL)` | Khớp thực tế (phân tích ở Mục 6) | **PASS** |
| `TC-PI12` | Không hợp lệ / Biên | `start_symbol` sai (`"X"`, `""`, `"   "`, `123`) | `INVALID_START_SYMBOL`, không crash | 4/4 biến thể đúng | **PASS** |
| `TC-PI13` | Không hợp lệ | 5 lỗi khác loại trên nhiều dòng xen dòng rỗng | Giữ đúng số dòng gốc `1, 3, 5, 6, 8` và sắp tăng dần | Khớp hoàn toàn | **PASS** |
| `TC-PI14` | Biên | Ánh xạ cột gốc sau chuẩn hóa `"   S   →  id  ｜  @"` | `INVALID_SYMBOL` tại cột `19` (vị trí `@` trên chuỗi gốc) | `column == 19` | **PASS** |
| `TC-PI15` | Không hợp lệ | Phủ đủ cả 11 giá trị `ErrorCode` & kiểm tra JSON serialization | Kích hoạt đủ `11/11` `ErrorCode`, `json.dumps` hợp lệ | 11/11 mã lỗi PASS | **PASS** |

### 4.3. Nhóm C — `removeEpsilon`: Ma trận trực tiếp / gián tiếp / biên (`TestRemoveEpsilonMatrix` — 13 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-RE01` | Hợp lệ | `ε` trực tiếp ở biến thường: `S -> id A`, `A -> num \| ε` | `nullable={A}`, không tạo `S0`, `S -> id A \| id`, `A -> num` | Khớp hoàn toàn | **PASS** |
| `TC-RE02` | Hợp lệ | `ε` gián tiếp 4 tầng: `S->A->B->C->D->a\|ε` | `iterations=[["D"],["C"],["B"],["A"],["S"]]`, giữ `S -> ε` (không cần `S0`) | Hội tụ đúng 5 lượt | **PASS** |
| `TC-RE03` | Biên (mũ $2^k$) | 4 biến nullable liên tiếp `S -> A B C D` | `S` có đúng $2^4 - 1 = 15$ luật khác rỗng + `S -> ε` (16 luật), không tạo `S0` | Đúng 16 luật, 0 trùng | **PASS** |
| `TC-RE04` | Biên (lọc trùng) | Cùng biến nullable lặp `S -> A A A A`, `A -> id \| ε` | `S` gộp còn 4 luật khác rỗng (`AAAA`, `AAA`, `AA`, `A`) + `S -> ε`, không tạo `S0` | Đúng 5 luật | **PASS** |
| `TC-RE05` | Biên (chu trình) | Chu trình 3 biến có `ε`: `A->B->C->A\|ε`, `S->A id` | Dừng sau 3 lượt `[["C"],["B"],["A"]]`, `S -> A id \| id` | Dừng đúng, khớp kết quả | **PASS** |
| `TC-RE06` | Biên (chu trình) | Chu trình 3 biến không có `ε`: `A->B->C->A`, `S->A\|id` | Dừng ngay lượt 1, `nullable=∅`, văn phạm giữ nguyên | Không lặp vô hạn | **PASS** |
| `TC-RE07` | Hợp lệ | Bảo toàn `S -> ε` khi `S` không ở RHS (`S -> AB`, `A->id\|ε`, `B->num\|ε`) | Giữ nguyên `S`, thêm `S -> ε`, `fresh_start_created=False`, `preserves_epsilon=True` | Khớp hoàn toàn | **PASS** |
| `TC-RE08` | Hợp lệ / Biên | Bảo toàn `S -> ε` khi `S` có ở RHS (`S -> a S b \| ε`) | Tạo `S0 -> S \| ε`, `S -> aSb \| ab`, `S0` không ở RHS | Khớp hoàn toàn | **PASS** |
| `TC-RE09` | Biên | `S` ở RHS nhưng `S ∉ nullable` (`S -> id S \| num`) | Giữ nguyên `S`, không tạo `S0` theo chuẩn Hopcroft (`preserves_epsilon=False`) | Khớp hoàn toàn | **PASS** |
| `TC-RE10` | Biên (trùng tên) | Grammar đã có sẵn `S0`, `S1` và cần tạo start mới: `S -> S0 S1 S \| ε` | Sinh tên mới `S2`, không ghi đè `S0`, `S1` | `start_symbol == "S2"` | **PASS** |
| `TC-RE11` | Biên | Văn phạm chỉ sinh `ε` (`S -> ε`) và gián tiếp (`S -> A`, `A -> ε`) | `S -> ε` giữ nguyên không tạo `S0`; biến `A` hết luật sinh cảnh báo | Khớp hoàn toàn | **PASS** |
| `TC-RE12` | Biên | Văn phạm rỗng `Grammar()` | Không crash, trả bản sao mới, có warning, `0 → 0` luật | Khớp hoàn toàn | **PASS** |
| `TC-RE13` | Hợp lệ | Văn phạm sạch không `ε`, `S` không ở RHS (`S->AB`, `A->id`, `B->num`) | Không tạo `S0`, `added_rules=[]`, `removed_rules=[]` | Không thay đổi thừa | **PASS** |

### 4.4. Nhóm D — Tích hợp đầu–cuối `parseGrammar → removeEpsilon` (`TestParserEpsilonIntegrationMatrix` — 15 test)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-IN01` | Tích hợp | ASCII chuẩn vs Unicode (`→`, `｜`, `\u00a0`, CRLF, dòng rỗng, luật trùng) qua toàn luồng | Output JSON `removeEpsilon(...).to_dict()` trùng khớp 100% | Khớp tuyệt đối | **PASS** |
| `TC-IN02` | Tích hợp | Terminal `id`/`num` đi qua `parseGrammar → removeEpsilon` (`E -> T A`, `T -> id\|num`, `A -> id T A\|ε`) | Token `id`/`num` giữ nguyên nguyên khối trong mọi biến thể | Khớp hoàn toàn | **PASS** |
| `TC-IN03` | Tích hợp / Biên | **Round-trip:** serialize output `removeEpsilon` (4 grammar gồm `S0`, `S2`, `id`, `num`, `ε`) rồi gọi lại `parseGrammar` | Parse thành công cả 4/4 và `to_dict()` giống hệt bản gốc | 4/4 ca PASS | **PASS** |
| `TC-IN04` | Tích hợp | **Bảo toàn ngôn ngữ:** BFS sinh chuỗi độ dài $\le 4$ trước & sau `removeEpsilon` trên 5 grammar (có `id`/`num`/`ε`) | `orig_lang == new_lang` trên cả 5/5 văn phạm | 5/5 ca PASS | **PASS** |
| `TC-IN05` | Tích hợp / Biên | **Bất biến đầu vào:** snapshot `deepcopy` trước/sau khi gọi `addFreshStart` và `removeEpsilon` | `Grammar` sau `parseGrammar` không bị mutate bất kỳ thuộc tính nào | Không mutation | **PASS** |
| `TC-IN06` | Tích hợp / Biên | **Determinism:** chạy lặp 5 lần `parseGrammar → removeEpsilon` | Cả 5 kết quả `to_dict()` bằng nhau tuyệt đối | 5/5 giống hệt | **PASS** |
| `TC-IN07` | Không hợp lệ | Truyền `parse_result.grammar` (`None`) từ input lỗi vào `removeEpsilon` | Ném `TypeError` rõ ràng, không xử lý dữ liệu lỗi | Raise `TypeError` | **PASS** |
| `TC-IN08` | Biên (hợp đồng T06) | Grammar có sẵn `S -> A` và sinh thêm self-loop `A -> A` | Không log thừa `S -> A` trong `added_rules`; giữ `A -> A` cho T06 | Khớp hợp đồng T06 | **PASS** |

---

## 5. Cách chạy kiểm thử bằng một lệnh & Kết quả thực tế

### 5.1. Môi trường thực thi

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`

### 5.2. Lệnh chạy kiểm thử

Chạy toàn bộ bộ test dự án bằng **một lệnh duy nhất**:

```powershell
python -m pytest -v
```

*(Hoặc khi dùng môi trường ảo `.venv` trên Windows: `.venv\Scripts\python.exe -m pytest -v`; chạy riêng T05: `.venv\Scripts\python.exe -m pytest tests/test_parser_epsilon.py -v`.)*

### 5.3. Bảng tổng hợp kết quả thực tế

| File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
|---|---|---:|---:|---:|---:|
| `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |
| `tests/test_parser.py` | T02 (TV5) | 46 | 46 | 0 | — |
| `tests/test_parser_errors.py` | T03 (TV5) | 60 | 60 | 0 | — |
| `tests/test_remove_epsilon.py` | T04 (TV2) | 52 | 52 | 0 | — |
| **`tests/test_parser_epsilon.py`** | **T05 (TV2)** | **80** | **80** | **0** | **0.46s** |
| **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T05** | **242** | **242** | **0** | **0.62s** |

> *Ghi chú:* Thời gian chạy trong bảng chỉ mang tính tham khảo. Thời gian chạy phụ thuộc cấu hình máy và môi trường Python.

Chi tiết phân bổ trong riêng `tests/test_parser_epsilon.py` (**80/80 PASS**):
- `TestParserValidMatrix`: **10 passed**
- `TestParserInvalidMatrix`: **42 passed**
- `TestRemoveEpsilonMatrix`: **13 passed**
- `TestParserEpsilonIntegrationMatrix`: **15 passed**

---

## 6. Phân tích lỗi phát hiện, hành vi biên và hạn chế hiện tại

Quá trình kiểm thử chéo Parser (T02/T03) và `removeEpsilon` (T04) ghi nhận **1 lỗi tự viết test đã sửa ngay** và **6 hạn chế/hành vi biên quan trọng** của hệ thống hiện tại:

### 6.1. Lỗi phát hiện và xử lý trong quá trình viết test T05
- Ở lần chạy đầu tiên, `test_pv03_multichar_terminals_adjacent_greedy_and_spaced` thất bại (`1 failed, 79 passed`) do chuỗi mẫu `"S -> idnum | mid | AidB"` dùng hai biến `A`, `B` nhưng chưa khai báo luật sinh cho `A`, `B`, khiến `parseGrammar` báo chính xác `UNDEFINED_VARIABLE`. Sau khi bổ sung `A -> a` và `B -> b`, cả **80/80 test T05** và **242/242 test toàn dự án** đều PASS.

### 6.2. Phân tích 6 hạn chế & hành vi biên của hệ thống hiện tại

| STT | Module | Hạn chế / Hành vi phát hiện | Minh chứng TC | Tác động & hướng xử lý |
|---|---|---|---|---|
| 1 | `tokenizer.py` | **Tách tham lam `id`/`num` không theo ranh giới từ:** regex `id\|num\|[a-z0-9]` tách `mid` thành `("m", "id")` thay vì `("m", "i", "d")`. | `TC-PV03` | Người dùng muốn nhập hai terminal đơn `i`, `d` kề nhau bắt buộc phải cách bằng khoảng trắng (`i d`). Cần ghi rõ trong hướng dẫn cú pháp ở UI (T10). |
| 2 | `tokenizer.py` | **Chưa hỗ trợ ký hiệu `λ` và một số ký hiệu đặc biệt (`%`, `!`, `[`, …):** Ký hiệu ngoài tập cho phép bị báo `INVALID_SYMBOL`, còn chữ `"epsilon"` bị tách thành 7 ký tự thường. *(Đã nâng cấp hỗ trợ `+`, `-`, `*`, `/`, `(`, `)` ở nhánh `fix/tokenizer-cnf-consistency`.)* | `TC-PI09` | Đã nhập trực tiếp được `E -> E + T \| T`, `F -> ( E ) \| id` và `S -> ( S ) \| ε`. Nếu cần dùng `λ`, nhóm có thể bổ sung chuẩn hóa `λ → ε` sau. |
| 3 | `tokenizer.py` | **Thứ tự số và dấu nháy trong tên biến:** Regex `[A-Z][0-9]*'*` nhận `A1'` là 1 biến nhưng tách `A'1` thành biến `A'` + terminal `1`. | `TC-PV10` | Cần quy ước thống nhất trong tài liệu và form nhập (chỉ số số đặt trước dấu nháy, vd `S0`, `A1'`). |
| 4 | `parser.py` | **Lỗi thứ cấp `UNDEFINED_VARIABLE` khi dòng khai báo hỏng cú pháp:** Với `S -> A\nA -> @`, vì dòng 2 lỗi nên `A` không được đăng ký vào `declared_variables`, kéo theo báo thêm `UNDEFINED_VARIABLE` cho `A` ở dòng 1. | `TC-PI11` | Không làm crash chương trình và có gợi ý sửa, nhưng người dùng có thể thấy 2 lỗi cho 1 nguyên nhân gốc. Có thể cải thiện sau bằng cách đăng ký trước LHS hợp lệ của các dòng lỗi vế phải. |
| 5 | `remove_epsilon.py` | **Tăng trưởng mũ $O(2^k)$ số luật sinh:** Với 4 biến nullable liên tiếp (`S -> A B C D`), số luật tăng từ 1 lên 15 ($2^4 - 1$). | `TC-RE03` | Bản chất lý thuyết của loại $\varepsilon$-production; với grammar lớn nhiều biến nullable có thể gây chậm ở thực nghiệm (T23). |
| 6 | `remove_epsilon.py` | **Chưa dọn biến hết luật sinh và unit self-loop trong cùng bước:** `S -> ε` để lại `S` rỗng luật sinh (có warning); `A -> SA` tạo self-loop `A -> A`. | `TC-RE11`, `TC-IN08` | Đúng theo ranh giới thiết kế pipeline; bắt buộc phải chạy nối tiếp `removeUnit` (T06) và `removeUseless` (T07) trước khi đưa vào `validateCNF` (T09) và CYK. |

---

## 7. Liên kết chuẩn bị cho mục báo cáo R19 và Test Runner tổng (T22)

- **Với mục báo cáo R19 (*Thiết kế bộ test CFG/CNF*, TV2 tổng hợp từ T05 + T15):**
  - T05 đã chốt xong nửa đầu của R19 gồm: ma trận test hợp lệ/sai cú pháp cho Parser, terminal nhiều ký tự `id`/`num`, `ε` trực tiếp/gián tiếp, bảo toàn `S → ε`, tạo `S0` theo chuẩn Hopcroft khi `S` sinh `ε` và xuất hiện ở vế phải, round-trip và bảo toàn ngôn ngữ.
  - Khi TV1 hoàn thành **T15** (`test_cnf` bao phủ `removeUnit`, `removeUseless`, thay terminal, binarization, `validateCNF` và *idempotence* toàn pipeline), TV2 sẽ ghép trực tiếp vào bảng tổng hợp của R19.
- **Với T22 (*Test runner tổng* của TV5):** File `tests/test_parser_epsilon.py` hoàn toàn độc lập, không phụ thuộc trạng thái ngoài, đặt theo chuẩn `test_*.py` của Pytest nên tự động được gom khi chạy `python -m pytest -v`.

---

## 8. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. Cách phân nhóm ma trận kiểm thử **Hợp lệ / Không hợp lệ / Biên** và lý do mỗi nhóm đều cần thiết (đáp ứng tiêu chí Kiểm thử & đánh giá 10%).
2. Cách xác định kết quả đúng (*Test Oracle*) mà không phụ thuộc cảm tính: đối chiếu Định lý 5.3, kiểm tra 2 hậu điều kiện bất biến (`_assert_epsilon_invariants`), kiểm chứng bảo toàn ngôn ngữ bằng BFS (`_derive_bounded_language`) và kiểm chứng *round-trip* qua `parseGrammar`.
3. Giải thích cụ thể các edge case tiêu biểu đã test: tách tham lam `id`/`num` vs `i d`, lỗi thứ cấp `UNDEFINED_VARIABLE` khi dòng khai báo hỏng, tránh trùng tên `S0`/`S1` thành `S2`, tạo `S0 -> S` không giữ `ε` khi `S` ở RHS nhưng không nullable, và chuỗi 4 biến nullable sinh $2^4 - 1 = 15$ luật.
4. Giải thích cách chạy toàn bộ 242 test dự án bằng một lệnh `python -m pytest -v` và cách chứng minh không gây regression cho T01–T04.

---

## 9. Minh chứng

- [x] Ảnh chụp terminal chạy riêng bộ test T05 (`pytest tests/test_parser_epsilon.py -v` — **80 passed**):

  ![T05 task tests passed](../contributions/TV2/evidence/T05/t05-task-tests-passed.png)

- [x] Ảnh chụp terminal chạy toàn dự án (`pytest -v` — **242 passed**):

  ![T05 all tests passed](../contributions/TV2/evidence/T05/t05-all-tests-passed.png)

- [x] Ảnh xác nhận 2 job GitHub Actions (`CI / test` và `CI / docker-build`) xanh (`All checks have passed`):

  ![T05 CI green](../contributions/TV2/evidence/T05/t05-ci-green.png)

- [x] Link Pull Request nhánh `feature/T05-test-parser-epsilon` vào `develop`: https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/8

---

## 10. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages — Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* — Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. Truy cập tại https://docs.pytest.org/ (ngày truy cập: 26/11/2026).
5. Tài liệu đóng góp nội bộ của nhóm: `docs/contributions/TV5/T02-cfg-parser.md`, `docs/contributions/TV5/T03-parser-errors.md`, `docs/contributions/TV2/T04-remove-epsilon.md`.

---

## 11. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát biên mã nguồn `tokenizer.py`, `normalizer.py`, `parser.py`, `remove_epsilon.py`, đề xuất ma trận kiểm thử, viết các ca test tham số hóa (`@pytest.mark.parametrize`) và biên tập tài liệu Markdown.
- **Phần tự kiểm chứng:** Toàn bộ 80 test T05 và 242 test toàn dự án đã được chạy thực tế bằng Pytest trên máy cục bộ (0 failed), đối chiếu từng kết quả `Expected / Actual` với mã nguồn và lý thuyết môn học; thành viên TV2 nắm vững logic từng ca test và chịu trách nhiệm giải thích khi bảo vệ.


<a id="source-06"></a>

## Nguồn 06 - T06 - TV3

- Tài liệu gốc: [T06-remove-unit.md](../contributions/TV3/T06-remove-unit.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV3/T06-remove-unit.md).
- Nhánh chính: `feature/T06-remove-unit`.
- PR liên quan: [#7](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/7), [#11](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/11), [#13](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/13).
- Số dòng nguồn: 326.

# T06 - Loại Bỏ Luật Sinh Đơn Vị Bằng Unit-Closure (Remove Unit Productions)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T06 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Nhóm công việc | Thuật toán cốt lõi (Core Algorithm - CNF Transformation) |
| Hàm chính | `remove_unit_productions`, `removeUnit`, `compute_unit_closures`, `RemoveUnitResult`, `UnitStepLog` |
| Nhánh GitHub | `feature/T06-remove-unit` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Hạn hoàn thành | 28/11/2026 |
| Trạng thái | Hoàn thành (100%) |
| Đầu ra bàn giao | `removeUnit + log`, bộ unit test, phân tích độ phức tạp, báo cáo đóng góp cá nhân |

---

## 2. Mục tiêu

Trong quy trình chuẩn hóa văn phạm phi ngữ cảnh CFG sang dạng chuẩn Chomsky (Chomsky Normal Form - CNF), việc loại bỏ các luật sinh đơn vị (Unit Productions) là bước bắt buộc nhằm loại bỏ chuỗi suy dẫn trung gian không trực tiếp sinh ra terminal hoặc phân tách nhị phân.

Mục tiêu cụ thể của T06:
1. Xây dựng đồ thị có hướng biểu diễn các luật sinh đơn vị $G_{unit} = (V, E_{unit})$.
2. Tính toán bao đóng đơn vị ($\text{Unit-Closure}$) cho từng biến $A \in V$ sử dụng thuật toán duyệt đồ thị (BFS).
3. Thay thế mọi luật đơn vị $A \to B$ bằng toàn bộ các luật không đơn vị (non-unit productions) của $B$; sau đó xóa sạch mọi luật đơn vị ban đầu.
4. Xử lý triệt để các chu trình đơn vị phức tạp ($A \to B \to A$ hoặc $S \to A \to B \to S$), tự vòng lặp ($A \to A$), loại bỏ luật trùng lặp và đảm bảo không thất thoát bất kỳ production hợp lệ nào.
5. Cung cấp dữ liệu log chi tiết (`closures`, `unit_graph`, `cycles`, `steps`, `added_productions`) phục vụ trực quan hóa trên giao diện web và giải thích từng bước cho người dùng.
6. Đạt độ bao phủ kiểm thử cao bằng Pytest với các trường hợp biên nghiêm ngặt.

---

## 3. Cơ sở lý thuyết

### 3.1. Định nghĩa Luật Sinh Đơn Vị (Unit Production)

Cho văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$.
Một luật sinh được gọi là **luật sinh đơn vị** (Unit Production) nếu nó có dạng:
$$A \to B$$
trong đó $A, B \in V$ (cả vế trái và vế phải đều là một biến / non-terminal).

- Các luật như $A \to a$ ($a \in \Sigma$) **không** phải là luật đơn vị (đó là luật sinh kết thúc).
- Các luật như $A \to BC$ ($B, C \in V$) **không** phải là luật đơn vị (đó là luật nhị phân).
- Các luật như $A \to \varepsilon$ **không** phải là luật đơn vị (đó là $\varepsilon$-production, được xử lý ở bước T05).
- Tự vòng lặp $A \to A$ ($A \in V$) là một trường hợp đặc biệt của luật đơn vị (unit self-loop) và phải bị triệt tiêu hoàn toàn.

### 3.2. Khái niệm Bao Đóng Đơn Vị (Unit-Closure)

Với mỗi biến $A \in V$, **bao đóng đơn vị** của $A$, ký hiệu là $\text{UNIT}(A)$ hay $\text{Unit-Closure}(A)$, là tập hợp tất cả các biến $B \in V$ sao cho từ $A$ có thể dẫn xuất ra $B$ chỉ thông qua một dãy hữu hạn các luật sinh đơn vị:
$$\text{UNIT}(A) = \{ B \in V \mid A \Rightarrow^* B \text{ sử dụng chỉ các luật sinh đơn vị} \}$$

**Tính chất:**
1. **Tính phản xạ (Reflexive):** Với mọi biến $A \in V$, ta luôn có $A \Rightarrow^* A$ (dẫn xuất qua 0 bước). Do đó:
   $$A \in \text{UNIT}(A)$$
2. **Tính bắc cầu (Transitive):** Nếu $B \in \text{UNIT}(A)$ và tồn tại luật đơn vị $B \to C$ ($C \in V$), thì:
   $$C \in \text{UNIT}(A)$$

### 3.3. Định lý Khử Luật Sinh Đơn Vị

**Định lý:**
Cho văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ không chứa $\varepsilon$-production. Ta có thể xây dựng văn phạm $G' = (V, \Sigma, P', S)$ tương đương ($L(G') = L(G)$) sao cho $P'$ không chứa bất kỳ luật sinh đơn vị nào.

**Quy tắc xây dựng tập luật sinh mới $P'$:**
Với mỗi biến $A \in V$:
- Tìm $\text{UNIT}(A)$.
- Với mỗi $B \in \text{UNIT}(A)$ và với mỗi luật sinh **không đơn vị** $B \to \alpha$ trong $P$ ($\alpha \notin V$):
  Thêm luật $A \to \alpha$ vào $P'$.
- Loại bỏ hoàn toàn tất cả các luật có dạng $A \to B$ ($B \in V$) khỏi $P'$.

---

## 4. Thiết kế giải thuật & Cấu trúc dữ liệu

### 4.1. Cấu trúc dữ liệu

- **Đồ thị đơn vị (`unit_graph`):** Biểu diễn dưới dạng danh sách kề `dict[str, set[str]]`, trong đó `unit_graph[A]` lưu tập hợp tất cả biến $B$ sao cho có luật $A \to B$.
- **Bao đóng đơn vị (`closures`):** `dict[str, set[str]]`, ánh xạ mỗi biến $A$ tới tập hợp $\text{UNIT}(A)$.
- **Bản ghi log (`log_data`):**
  - `original_unit_count`: Số lượng luật đơn vị ban đầu.
  - `original_unit_rules`: Danh sách các cặp $(A, B)$ của luật đơn vị gốc.
  - `unit_graph`: Danh sách kề biểu diễn đồ thị.
  - `unit_closures`: Bao đóng đơn vị của từng biến.
  - `cycles`: Danh sách các chu trình đơn vị phát hiện được.
  - `added_productions`: Danh sách các luật mới được kế thừa cho từng biến.
  - `steps`: Nhật ký các bước xử lý từng bước dạng văn bản.
  - `initial_production_count`, `final_production_count`: Thống kê trước và sau.

### 4.2. Luồng thuật toán (Pseudocode)

```text
Algorithm remove_unit_productions(Grammar G):
    Input: Văn phạm CFG G = (V, Σ, P, S)
    Output: Văn phạm G' không chứa unit productions và log thực thi

    1. Khởi tạo G_unit = (V, E) với E = {}
    2. Với mỗi (A -> rhs) trong P:
           Nếu len(rhs) == 1 và rhs[0] thuộc V:
               Thêm cạnh (A, rhs[0]) vào G_unit

    3. Với mỗi biến A thuộc V:
           UNIT[A] = {A}
           Queue Q = [A]
           Trong khi Q không rỗng:
               curr = Q.dequeue()
               Với mỗi B thuộc G_unit[curr]:
                   Nếu B chưa có trong UNIT[A]:
                       Thêm B vào UNIT[A]
                       Q.enqueue(B)

    4. Khởi tạo P' = {v: {} với mọi v thuộc V}
    5. Với mỗi A thuộc V:
           Với mỗi B thuộc UNIT[A]:
               Với mỗi (B -> alpha) trong P:
                   Nếu NOT (len(alpha) == 1 và alpha[0] thuộc V):
                       Thêm (A -> alpha) vào P'[A]

    6. G'.productions = P'
    7. Trả về (G', log)
```

---

## 5. Cài đặt chi tiết (Code Walkthrough)

Toàn bộ thuật toán được đóng gói tại file:
[`app/algorithms/cnf/remove_unit.py`](../../app/algorithms/cnf/remove_unit.py)

### 5.1. Nhận diện luật đơn vị

```python
def is_unit_production(rhs: Production, variables: set[str]) -> bool:
    return len(rhs) == 1 and rhs[0] in variables
```
Hàm kiểm tra điều kiện cần và đủ: vế phải có đúng 1 ký hiệu và ký hiệu đó nằm trong tập biến `variables`.

### 5.2. Tính toán Unit-Closure bằng BFS

```python
def compute_unit_closures(grammar: Grammar) -> dict[str, set[str]]:
    graph = build_unit_graph(grammar)
    closures: dict[str, set[str]] = {}

    for var in sorted(grammar.variables):
        closure: set[str] = {var}
        queue: deque[str] = deque([var])

        while queue:
            current = queue.popleft()
            for neighbor in graph.get(current, set()):
                if neighbor not in closure:
                    closure.add(neighbor)
                    queue.append(neighbor)

        closures[var] = closure

    return closures
```
- Khởi tạo `closure = {var}` đảm bảo tính phản xạ.
- Duyệt theo BFS qua hàng đợi `deque` đảm bảo thăm mọi biến liên thông một cách có thứ tự và tránh lặp vô tận khi gặp chu trình.

### 5.3. Xử lý chu trình và tái tạo luật sinh

```python
for var in sorted(grammar.variables):
    unit_closure = closures.get(var, {var})
    for target_var in sorted(unit_closure):
        for rhs in grammar.get_productions(target_var):
            if not is_unit_production(rhs, grammar.variables):
                if rhs not in new_grammar.get_productions(var):
                    new_grammar.add_production(var, rhs)
```
- Sử dụng tập hợp `set[Production]` để tự động loại bỏ các luật sinh trùng lặp khi gom luật từ chu trình hoặc đồ thị nhánh (diamond).
- Toàn bộ luật đơn vị cũ không được đưa vào `new_grammar`, qua đó triệt tiêu sạch 100% luật đơn vị.

---

## 6. Phân tích độ phức tạp thuật toán

Cho:
- $|V|$: Số lượng biến (non-terminals) trong văn phạm.
- $|P|$: Tổng số lượng luật sinh ban đầu.
- $|\Sigma|$: Số lượng ký hiệu kết thúc (terminals).
- $E_{unit} \le |V|^2$: Số lượng luật đơn vị (cung trên đồ thị đơn vị).

### 6.1. Độ phức tạp thời gian (Time Complexity)

1. **Xây dựng đồ thị đơn vị (`build_unit_graph`):**
   - Duyệt qua từng luật sinh trong $P$: $O(|P|)$.
2. **Tính bao đóng đơn vị (`compute_unit_closures`):**
   - Với mỗi biến $A \in V$ (tổng cộng $|V|$ biến), ta chạy BFS trên đồ thị đơn vị có tối đa $|V|$ đỉnh và $|E_{unit}|$ cạnh.
   - Chi phí mỗi lần BFS: $O(|V| + |E_{unit}|)$.
   - Tổng chi phí tính bao đóng: $O(|V| \cdot (|V| + |E_{unit}|))$.
   - Trong trường hợp xấu nhất ($|E_{unit}| = O(|V|^2)$), thời gian là $O(|V|^3)$. Với văn phạm thực tế, $|E_{unit}| \ll |V|^2$, chi phí gần với $O(|V|^2)$.
3. **Phát hiện chu trình (`detect_unit_cycles`):**
   - Chạy DFS trên đồ thị đơn vị: $O(|V| + |E_{unit}|)$.
4. **Tái tạo tập luật sinh không đơn vị:**
   - Với mỗi biến $A \in V$, duyệt qua từng biến $B \in \text{UNIT}(A)$ ($|\text{UNIT}(A)| \le |V|$), và với mỗi $B$ duyệt qua các luật sinh của $B$: $O(|V| \cdot |P|)$.

**Tổng độ phức tạp thời gian:**
$$\mathcal{O}(|P| + |V| \cdot (|V| + |E_{unit}|) + |V| \cdot |P|) = \mathcal{O}(|V|^3 + |V| \cdot |P|)$$
Với các grammar nhỏ trong bộ test hiện tại, thời gian xử lý là rất nhỏ; việc đánh giá định lượng sẽ được thực hiện ở T23.

### 6.2. Độ phức tạp không gian (Space Complexity)

- Đồ thị đơn vị: $O(|V| + |E_{unit}|)$.
- Bảng bao đóng `closures`: lưu tối đa $|V| \times |V|$ phần tử $\implies O(|V|^2)$.
- Hàng đợi BFS: tối đa $|V|$ phần tử $\implies O(|V|)$.
- Văn phạm mới $G'$: chứa tối đa $|V| \times |P|$ luật sinh $\implies O(|V| \cdot |P|)$.

**Tổng độ phức tạp không gian:**
$$\mathcal{O}(|V|^2 + |V| \cdot |P|)$$

---

## 7. Kịch bản kiểm thử & Edge Cases

Bộ kiểm thử được viết độc lập tại:
[`tests/test_cnf_unit.py`](../../tests/test_cnf_unit.py)

### 7.1. Bảng ma trận kiểm thử

| STT | Hàm kiểm thử | Kịch bản / Input | Kỳ vọng | Kết quả |
|---|---|---|---|---|
| 1 | `test_is_unit_production` | `("A",)`, `("a",)`, `("A","B")`, `()` | Nhận diện chính xác chỉ luật có 1 biến | PASSED |
| 2 | `test_remove_unit_simple` | $S \to A \mid b$, $A \to a$ | $S \to a \mid b$, $A \to a$; UNIT(S)={A,S} | PASSED |
| 3 | `test_remove_unit_long_chain` | $S \to A \to B \to C \to d \mid e$ | Mọi biến đều có $\{d, e\}$, không còn luật đơn vị | PASSED |
| 4 | `test_remove_unit_cycle_two_variables` | $A \to B \mid a$, $B \to A \mid b$ | $A \to a \mid b$, $B \to a \mid b$, phát hiện chu trình | PASSED |
| 5 | `test_remove_unit_cycle_three_variables` | $S \to A \to B \to S$, $B \to c$ | $S, A, B$ đều sinh $c$, không vòng lặp vô tận | PASSED |
| 6 | `test_remove_unit_self_loop` | $A \to A \mid a$ | $A \to a$, tự vòng lặp bị xóa sạch | PASSED |
| 7 | `test_remove_unit_no_unit_productions` | $S \to AB \mid a$, $A \to b$ | Văn phạm không có luật đơn vị giữ nguyên không đổi | PASSED |
| 8 | `test_remove_unit_variable_with_no_productions` | $S \to A \mid a$, $A$ rỗng | $S \to a$, $A$ không sinh luật | PASSED |
| 9 | `test_remove_unit_diamond_graph` | $S \to A \mid B$, $A \to C$, $B \to C$, $C \to c$ | $S \to c$, không nhân bản trùng lặp | PASSED |
| 10 | `test_remove_unit_preserves_epsilon_and_binary` | $S \to A$, $A \to ab \mid \varepsilon$ | $S \to ab \mid \varepsilon$, $A \to ab \mid \varepsilon$ | PASSED |
| 11 | `test_remove_unit_immutability` | Kiểm tra văn phạm truyền vào hàm | Đối tượng đầu vào không bị biến đổi đột biến (pure function) | PASSED |
| 12 | `test_removeUnit_alias_consistency` | Gọi `removeUnit` và `remove_unit_productions` | Kết quả trả về giống hệt nhau | PASSED |
| 13 | `test_remove_unit_invalid_input` | `None`, `"S -> A"`, `123`, `[]` (4 cases) | Ném `TypeError` rõ ràng khi đầu vào sai kiểu | PASSED |
| 14 | `test_remove_unit_idempotence` | Chạy `removeUnit` 2 lần liên tiếp | Kết quả lần 2 trùng khớp lần 1, không còn unit | PASSED |
| 15 | `test_integration_parser_remove_epsilon_and_remove_unit` | `parseGrammar` $\to$ `removeEpsilon` $\to$ `removeUnit` (2 cases) | Hết unit, chỉ còn $\varepsilon$ hợp lệ ở start symbol, bảo toàn immutability | PASSED |
| 16 | `test_remove_unit_returns_result_dataclass` | Kiểm tra `RemoveUnitResult` & `UnitStepLog` | Trả về dataclass chuẩn hóa `.grammar`, `.log`, `.to_dict()` và tương thích unpack tuple | PASSED |

### 7.2. Kết quả chạy Pytest

```powershell
.\.venv\Scripts\pytest.exe tests/test_cnf_unit.py -v
```

Kết quả:
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.2.0, pluggy-1.7.0
rootdir: D:\Document UEH\NNHT\cfg-cnf-cyk-visualizer
collected 20 items

tests/test_cnf_unit.py::test_is_unit_production PASSED                   [  5%]
tests/test_cnf_unit.py::test_remove_unit_simple PASSED                   [ 10%]
tests/test_cnf_unit.py::test_remove_unit_long_chain PASSED               [ 15%]
tests/test_cnf_unit.py::test_remove_unit_cycle_two_variables PASSED      [ 20%]
tests/test_cnf_unit.py::test_remove_unit_cycle_three_variables PASSED    [ 25%]
tests/test_cnf_unit.py::test_remove_unit_self_loop PASSED                [ 30%]
tests/test_cnf_unit.py::test_remove_unit_no_unit_productions PASSED      [ 35%]
tests/test_cnf_unit.py::test_remove_unit_variable_with_no_productions PASSED [ 40%]
tests/test_cnf_unit.py::test_remove_unit_diamond_graph PASSED            [ 45%]
tests/test_cnf_unit.py::test_remove_unit_preserves_epsilon_and_binary_productions PASSED [ 50%]
tests/test_cnf_unit.py::test_remove_unit_immutability PASSED             [ 55%]
tests/test_cnf_unit.py::test_removeUnit_alias_consistency PASSED         [ 60%]
tests/test_cnf_unit.py::test_remove_unit_invalid_input[None] PASSED      [ 65%]
tests/test_cnf_unit.py::test_remove_unit_invalid_input[S -> A] PASSED    [ 70%]
tests/test_cnf_unit.py::test_remove_unit_invalid_input[123] PASSED       [ 75%]
tests/test_cnf_unit.py::test_remove_unit_invalid_input[bad_input3] PASSED [ 80%]
tests/test_cnf_unit.py::test_remove_unit_idempotence PASSED              [ 85%]
tests/test_cnf_unit.py::test_integration_parser_remove_epsilon_and_remove_unit[S -> A | \u03b5\nA -> B | a\nB -> b] PASSED [ 90%]
tests/test_cnf_unit.py::test_integration_parser_remove_epsilon_and_remove_unit[S -> a A | B\nA -> b | \u03b5\nB -> C\nC -> c] PASSED [ 95%]
tests/test_cnf_unit.py::test_remove_unit_returns_result_dataclass PASSED [100%]

============================= 20 passed in 1.32s ==============================
```

Toàn bộ test suite của dự án (`.\.venv\Scripts\pytest.exe -q`): **332 passed in 2.82s**.

### 7.3. Minh chứng & Pull Request

- **PR #7 (`feature/T06-remove-unit` $\to$ `develop`):** Đã được merge tại commit `489625c`.
- **Thư mục ảnh minh chứng:** `docs/contributions/TV3/evidence/T06/`

![T06 tests 20 passed](../contributions/TV3/evidence/T06/01-t06-tests-20-passed.png)

![All tests 332 passed](../contributions/TV3/evidence/T06/02-all-tests-332-passed.png)

![PR #7 merged](../contributions/TV3/evidence/T06/03-pr7-merged.png)

![GitHub Actions passed](../contributions/TV3/evidence/T06/04-github-actions-passed.png)

---

## 8. Chuẩn bị nội dung bảo vệ đồ án (Oral Defense Q&A)

### Câu hỏi 1: Tại sao phải tính Unit-Closure thay vì chỉ duyệt thay thế từng bước một?
> **Trả lời:**
> Nếu duyệt thay thế từng bước đơn lẻ (ví dụ gặp $A \to B$ thì thay $B$ bằng vế phải của $B$), trong trường hợp có chu trình như $A \to B$ và $B \to A$, thuật toán thay thế tham lam sẽ rơi vào **vòng lặp vô tận (infinite recursion / loop)** hoặc sinh ra các luật tự lặp như $A \to A$.
> Phương pháp **Unit-Closure** giải quyết bài toán ở mức đồ thị: tính tập hợp tất cả các biến $B$ mà $A$ có thể dẫn xuất đến. Bằng cách dùng BFS/DFS trên tập hữu hạn các đỉnh $V$, thuật toán luôn dừng, xử lý chu trình tự nhiên mà không bao giờ bị đệ quy vô hạn.

### Câu hỏi 2: Thứ tự chuẩn hóa CNF có ảnh hưởng đến việc loại bỏ unit production không?
> **Trả lời:**
> Có. Thứ tự chuẩn hóa tiêu chuẩn theo giáo trình UEH (Chương 4 & 5) là:
> 1. Loại bỏ $\varepsilon$-productions.
> 2. Loại bỏ Unit productions.
> 3. Loại bỏ ký hiệu vô ích (Useless symbols: non-generating và unreachable).
> 4. Thay thế terminal trong luật dài và phân tách nhị phân (Binarization).
>
> Nếu loại bỏ unit production **trước** khi loại $\varepsilon$, một luật $A \to B$ và $B \to \varepsilon$ sẽ biến thành $A \to \varepsilon$, vô tình tạo thêm luật rỗng mới và làm chu trình xử lý bị xáo trộn. Do đó, loại $\varepsilon$ phải được thực hiện trước.

### Câu hỏi 3: Nếu văn phạm có biến $B$ chỉ có luật $A \to B$ mà $B$ không có luật sinh nào thì sao?
> **Trả lời:**
> $\text{UNIT}(A)$ sẽ chứa $B$. Khi duyệt các luật không đơn vị của $B$, vì $B$ không có luật nào nên không có luật mới nào được thêm vào $A$ từ $B$. Biến $B$ trở thành biến vô ích (non-generating hoặc unreachable) và sẽ được dọn dẹp sạch sẽ ở bước T07 tiếp theo.

---

## 9. Kết luận

Task T06 đã hoàn thành xuất sắc toàn bộ checklist được giao:
- [x] Xây dựng đồ thị unit production và tính unit-closure bằng BFS.
- [x] Thay thế $A \to B$ bằng các non-unit production của $B$ và xóa sạch luật unit.
- [x] Xử lý trơn tru các chu trình $A \to B \to A$, self-loop, diamond graph, không sót luật hợp lệ.
- [x] Viết 20 test case chuyên sâu (bao gồm input validation, idempotence, `RemoveUnitResult` dataclass và tích hợp T04 $\to$ T06) đạt 100% pass rate.
- [x] Cung cấp đầy đủ hàm `remove_unit_productions` kèm alias `removeUnit` và cấu trúc log chi tiết.
- [x] Soạn thảo báo cáo kỹ thuật hoàn chỉnh tại `docs/contributions/TV3/T06-remove-unit.md`.


<a id="source-07"></a>

## Nguồn 07 - T07 - TV5

- Tài liệu gốc: [T07-remove-useless.md](../contributions/TV5/T07-remove-useless.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV5/T07-remove-useless.md).
- Nhánh chính: `feature/T07-remove-useless`.
- PR liên quan: [#9](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/9), [#10](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/10).
- Số dòng nguồn: 293.

# T07 - Loại bỏ ký hiệu vô ích (Remove Useless Symbols)

## 1. Thông tin nhiệm vụ

| Thuộc tính | Nội dung |
|---|---|
| Thành viên | Tuấn - TV5 |
| Dự án | CFG-CNF-CYK Visualizer |
| Mã nhiệm vụ | T07 |
| Nhánh phát triển | feature/T07-remove-useless |
| Hàm chính | removeUseless() |
| Đầu vào | Grammar |
| Đầu ra | RemoveUselessResult |
| PR triển khai | [PR #9](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/9) |
| Trạng thái PR #9 | Approved, CI passed, merged |
| Commit merge | 9be14a0 |

## 2. Mục tiêu và cơ sở lý thuyết

T07 thực hiện loại bỏ ký hiệu vô ích trong văn phạm phi ngữ cảnh G = (V, Σ, P, S), cập nhật tập biến V, tập terminal Σ và tập luật sinh P, đồng thời bảo toàn ngôn ngữ L(G) và không thay đổi Grammar đầu vào.

- Generating: Biến A có khả năng sinh chuỗi w thuộc Σ*, tức A ⇒* w, bao gồm epsilon.
- Non-generating: Biến không thể sinh chuỗi terminal.
- Reachable: Ký hiệu X có thể xuất hiện trong quá trình suy dẫn từ S, tức S ⇒* αXβ.
- Unreachable: Ký hiệu không thể tiếp cận từ S.
- Useful symbol: Ký hiệu tham gia được vào một quá trình suy dẫn hoàn chỉnh từ S đến chuỗi terminal.

Thuật toán phải loại non-generating trước, sau đó loại unreachable trên văn phạm trung gian. Nếu thực hiện ngược lại, một số biến reachable ban đầu có thể trở thành unreachable sau khi loại các luật chứa biến non-generating.

## 3. Thiết kế và thuật toán

~~~mermaid
flowchart TD
    A[Grammar Input] --> B[Find Generating Variables]
    B --> C[Remove Non-generating]
    C --> D[Intermediate Grammar]
    D --> E[Find Reachable Symbols]
    E --> F[Remove Unreachable]
    F --> G[Output Grammar and Log]
~~~

| Thành phần | Chức năng |
|---|---|
| find_generating_variables() | Tìm generating bằng lặp điểm cố định |
| remove_non_generating() | Loại biến non-generating và luật liên quan |
| find_reachable_symbols() | Tìm biến và terminal reachable bằng BFS |
| remove_unreachable() | Loại ký hiệu unreachable |
| removeUseless() | Điều phối hai giai đoạn xử lý |
| remove_useless_symbols() | Alias của removeUseless() |
| UselessRuleChange | Ghi nhận luật sinh bị loại và lý do |
| UselessStepLog | Lưu log chi tiết quá trình biến đổi |
| RemoveUselessResult | Chứa Grammar kết quả và log |

**Giai đoạn 1 - Non-generating:** Khởi tạo Generating = ∅. Duyệt các luật A → α, nếu mọi ký hiệu trong α thuộc Σ ∪ Generating thì thêm A vào tập generating mới. Lặp đến khi tập generating không thay đổi. Loại các biến không generating và mọi luật sinh liên quan. Epsilon được biểu diễn bằng tuple rỗng nên cũng thỏa điều kiện generating.

**Giai đoạn 2 - Unreachable:** Khởi tạo ReachableVariables = {S}, ReachableTerminals = ∅ và hàng đợi chứa S. Dùng BFS duyệt các luật sinh trên Grammar trung gian, ghi nhận terminal và đưa các biến chưa thăm vào hàng đợi. Sau khi duyệt xong, loại các ký hiệu và luật sinh không reachable.

~~~text
Input: Grammar G
Output: RemoveUselessResult

1. Tìm generating variables bằng lặp điểm cố định.
2. Loại non-generating để tạo Grammar G1.
3. Tìm reachable symbols trên G1 bằng BFS.
4. Loại unreachable để tạo Grammar G2.
5. Cập nhật V, Σ, P và giữ nguyên start symbol.
6. Ghi nhận luật sinh, ký hiệu bị loại và log biến đổi.
7. Trả về Grammar G2 cùng log.
~~~

Nếu S không generating, ngôn ngữ là tập rỗng. Thuật toán giữ V = {S}, Σ = ∅ và P = ∅ để bảo toàn cấu trúc Grammar. Không thêm S → ε vì L(G) = ∅ khác với L(G) = {ε}.

## 4. Ví dụ minh họa

~~~text
S -> AB | a
A -> b
B -> B
C -> c
~~~

| Giai đoạn | Kết quả |
|---|---|
| Generating | {S, A, C} |
| Non-generating | {B} |
| Luật bị loại ở giai đoạn 1 | S → AB, B → B |
| Grammar trung gian | S → a; A → b; C → c |
| Reachable | {S, a} |
| Unreachable | {A, C, b, c} |
| Luật bị loại ở giai đoạn 2 | A → b, C → c |
| Grammar cuối cùng | S → a |

| Thành phần | Ban đầu | Sau generating | Sau reachable |
|---|---|---|---|
| V | {S, A, B, C} | {S, A, C} | {S} |
| Σ | {a, b, c} | {a, b, c} | {a} |
| Số luật sinh | 5 | 3 | 1 |

Kết quả loại 3 biến, 2 terminal và 4 luật sinh, đồng thời bảo toàn L(G) = L(G') = {a}.

## 5. Tính đúng đắn và độ phức tạp

Gọi G1 là văn phạm sau khi loại non-generating, G2 là văn phạm sau khi loại unreachable. Mọi quá trình suy dẫn thành công từ S đến chuỗi terminal chỉ có thể sử dụng biến generating, do đó loại non-generating không làm mất chuỗi thuộc L(G). Tương tự, các ký hiệu unreachable không xuất hiện trong bất kỳ quá trình suy dẫn nào từ S nên việc loại chúng không làm thay đổi ngôn ngữ. Hai giai đoạn chỉ loại luật sinh, không tạo luật mới. Suy ra L(G) = L(G1) = L(G2).

Quy ước n = |V|, t = |Σ|, p = |P|, m là tổng số ký hiệu ở vế phải các luật sinh.

| Giai đoạn | Thời gian xử lý cốt lõi |
|---|---|
| Tìm generating | O((n+1)(n+t+p+m)) |
| Loại non-generating | O(n+t+p+m) |
| Tìm reachable bằng BFS | O(n+p+m) |
| Loại unreachable | O(n+t+p+m) |

Mỗi vòng generating bổ sung ít nhất một biến hoặc kết thúc nên có tối đa n vòng bổ sung. BFS đưa mỗi biến vào hàng đợi tối đa một lần. Độ phức tạp bộ nhớ bổ sung là O(n+t+p+m). Phân tích giả định tra cứu set/dictionary có chi phí trung bình O(1), chưa tính đầy đủ chi phí sắp xếp phục vụ determinism và sao chép dữ liệu log.

## 6. Giao diện và log biến đổi

RemoveUselessResult chứa grammar và log, hỗ trợ to_dict() để chuyển sang dữ liệu tương thích JSON phục vụ API và trực quan hóa.

| Nhóm dữ liệu log | Thuộc tính |
|---|---|
| Tên bước | step |
| Generating | generating_variables, generating_iterations, non_generating_variables |
| Reachable | reachable_variables, reachable_terminals |
| Unreachable | unreachable_variables, unreachable_terminals |
| Ký hiệu bị loại | removed_variables, removed_terminals |
| Luật sinh bị loại | removed_rules |
| Số luật sinh | rule_count_before, rule_count_after |
| Trạng thái | empty_language, warnings |
| Grammar snapshots | grammar_before, grammar_after_generating, grammar_after |

Mỗi UselessRuleChange lưu action, lhs, rhs, reason và phase; to_dict() bổ sung trường rule để hiển thị luật sinh. Phase nhận giá trị non_generating hoặc unreachable. Các danh sách được sắp xếp nhằm đảm bảo kết quả và log T07 nhất quán. Grammar kết quả độc lập với Grammar đầu vào.

## 7. Tích hợp pipeline CNF

T07 tái sử dụng Grammar Model của T02 và tương thích với Parser T03, removeEpsilon của T04 và removeUnit của T06. T04 và T07 trả về dataclass, T06 trả về tuple[Grammar, dict].

~~~python
from app.services.parser import parseGrammar
from app.algorithms.cnf import (
    removeEpsilon,
    removeUnit,
    removeUseless,
)

parsed = parseGrammar("S -> AB\nA -> ε\nB -> b")

if parsed.success:
    epsilon_result = removeEpsilon(parsed.grammar)
    unit_grammar, unit_log = removeUnit(epsilon_result.grammar)
    result = removeUseless(unit_grammar)

    print(result.grammar.to_dict())
    print(result.log.to_dict())
~~~

Pipeline đã được kiểm thử theo thứ tự parseGrammar → removeEpsilon → removeUnit → removeUseless. Kết quả trung gian không bị thay đổi ngoài ý muốn, không còn luật đơn vị, loại bỏ ký hiệu vô ích và bảo toàn epsilon của start symbol khi cần.

## 8. Kiểm thử

Môi trường: Windows, Python 3.11.9, Pytest 9.2.0, VS Code, PowerShell và .venv.

| Test class | Số test | PASS | FAIL |
|---|---:|---:|---:|
| TestGeneratingVariables | 10 | 10 | 0 |
| TestRemoveNonGenerating | 8 | 8 | 0 |
| TestReachableSymbols | 8 | 8 | 0 |
| TestRemoveUnreachable | 8 | 8 | 0 |
| TestRemoveUseless | 16 | 16 | 0 |
| TestUselessLogAndIntegration | 10 | 10 | 0 |
| TestFullCNFPipeline | 10 | 10 | 0 |
| Tổng T07 | 70 | 70 | 0 |
| Các test khác | 261 | 261 | 0 |
| Toàn dự án | 331 | 331 | 0 |

### 8.1. Kiểm thử tích hợp bổ sung

| Mã | Nội dung kiểm thử | Kết quả |
|---|---|---|
| INT01 | Pipeline Parser → T04 → T06 → T07 | PASS |
| INT02 | Không còn luật sinh đơn vị | PASS |
| INT03 | Không còn biến non-generating với ngôn ngữ khác rỗng | PASS |
| INT04 | Không còn ký hiệu unreachable | PASS |
| INT05 | Không mutation Grammar đầu vào và trung gian | PASS |
| INT06 | Bảo toàn epsilon của start symbol | PASS |
| INT07 | Xử lý ngôn ngữ rỗng | PASS |
| INT08 | Xử lý chu trình unit production | PASS |
| INT09 | Determinism của kết quả và log T07 | PASS |
| INT10 | Log và JSON serialization sau T06 | PASS |

### 8.2. Kết quả thực tế và tái lập

| Bộ kiểm thử | Kết quả | Thời gian |
|---|---|---|
| Test tích hợp | 10/10 PASS | 0.30s |
| Toàn bộ T07 | 70/70 PASS | 0.25s |
| Toàn bộ dự án | 331/331 PASS | 0.69s |

~~~powershell
python -m pytest tests/test_remove_useless.py::TestFullCNFPipeline -v
python -m pytest tests/test_remove_useless.py -q
python -m pytest -q
~~~

Trước khi bổ sung kiểm thử tích hợp, dự án có 321 test PASS. Sau khi bổ sung 10 test mới, toàn dự án đạt 331 test PASS, trong đó có 70 test T07. Tất cả test T07 đều có thể tái lập từ tests/test_remove_useless.py.

## 9. Minh chứng

**Hình 1. Kết quả 70 test T07**

![T07 tests](../contributions/TV5/evidence/T07/01-t07-tests-70-passed.png)

**Hình 2. Kết quả 331 test toàn dự án**

![All tests](../contributions/TV5/evidence/T07/02-all-tests-331-passed.png)

**Hình 3. PR #9 được approve**

![PR approved](../contributions/TV5/evidence/T07/03-pr9-approved.png)

**Hình 4. PR #9 đã merge vào develop**

![PR merged](../contributions/TV5/evidence/T07/04-pr9-merged.png)

**Hình 5. GitHub Actions của PR #9 thành công**

![GitHub Actions](../contributions/TV5/evidence/T07/05-github-actions-passed.png)

**Hình 6. Kết quả 10 test tích hợp T06 - T07**

![Pipeline tests](../contributions/TV5/evidence/T07/06-pipeline-tests-10-passed.png)

Liên kết kiểm chứng: [PR #9](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/9) | [GitHub Actions](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/actions/runs/47360147327).

## 10. Các file đóng góp

| File | Nội dung |
|---|---|
| app/algorithms/cnf/remove_useless.py | Thuật toán và log T07 |
| app/algorithms/cnf/__init__.py | Export module T07 |
| tests/test_remove_useless.py | 60 test ban đầu và 10 test tích hợp bổ sung |
| docs/contributions/TV5/T07-remove-useless.md | Tài liệu bàn giao |
| docs/contributions/TV5/evidence/T07/ | Ảnh minh chứng kiểm thử, PR và CI |

## 11. Hạn chế và hướng phát triển

- Thuật toán giả định đầu vào là Grammar có cấu trúc CFG hợp lệ.
- Lặp điểm cố định có thể tối ưu bằng worklist cho văn phạm lớn.
- Log lưu ba trạng thái Grammar nên phát sinh chi phí bộ nhớ.
- Dictionary snapshot chưa được sao chép sâu khi gọi to_dict().
- Chưa benchmark trên văn phạm lớn hoặc kiểm thử determinism giữa các tiến trình có PYTHONHASHSEED khác nhau.
- Chưa kiểm thử tích hợp với T08 và CYK.

## 12. Checklist bàn giao

### Triển khai ban đầu - PR #9

- [x] Tìm và loại non-generating bằng lặp điểm cố định.
- [x] Tìm và loại unreachable bằng BFS.
- [x] Cập nhật V, Σ, P và bảo toàn ngôn ngữ.
- [x] Xử lý epsilon, ngôn ngữ rỗng và chu trình.
- [x] Không mutation, determinism và idempotence.
- [x] Log biến đổi và JSON serialization.
- [x] Export module và kiểm thử tự động.
- [x] Hoàn thành tài liệu Markdown ban đầu.
- [x] Commit và push.
- [x] GitHub Actions - test và docker-build.
- [x] Pull Request #9 được approve và merge vào develop.

### Hoàn thiện theo nhận xét của leader

- [x] Đồng bộ T06 và T07 từ develop.
- [x] Bổ sung 10 test tích hợp pipeline.
- [x] Kiểm thử T07 đạt 70/70 PASS.
- [x] Kiểm thử toàn dự án đạt 331/331 PASS.
- [x] Cập nhật số liệu kiểm thử và tài liệu.
- [x] Bổ sung đầy đủ ảnh minh chứng.
- [ ] Commit, push và tạo PR bổ sung.
- [ ] CI, review và merge PR bổ sung.
- [ ] Cập nhật trạng thái T07 trên Sheet.

## 13. Tài liệu tham khảo

1. Hopcroft, Motwani & Ullman. Introduction to Automata Theory, Languages, and Computation, 3rd Edition.
2. Michael Sipser. Introduction to the Theory of Computation, 3rd Edition.
3. Python 3.11 - collections: https://docs.python.org/3.11/library/collections.html
4. Python 3.11 - dataclasses: https://docs.python.org/3.11/library/dataclasses.html
5. Pytest Documentation: https://docs.pytest.org/
6. Tài liệu nội bộ T02, T03, T04, T05 và T06 của nhóm.

## 14. Kết luận

T07 hoàn thành thuật toán loại ký hiệu vô ích bằng lặp điểm cố định và BFS, bảo toàn ngôn ngữ, không thay đổi Grammar đầu vào và hỗ trợ log phục vụ trực quan hóa. PR #9 đã được approve, CI passed và merge. Sau khi bổ sung kiểm thử tích hợp với T06 theo nhận xét của leader, kết quả local đạt 10/10 test tích hợp, 70/70 test T07 và 331/331 test toàn dự án. Phần bổ sung đang được hoàn thiện để bàn giao qua PR tiếp theo.


<a id="source-08"></a>

## Nguồn 08 - T08 - TV3

- Tài liệu gốc: [T08-terminal-binarization.md](../contributions/TV3/T08-terminal-binarization.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV3/T08-terminal-binarization.md).
- Nhánh chính: `feature/T08-terminal-binarization`.
- PR liên quan: [#12](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/12), [#13](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/13), [#17](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/17).
- Số dòng nguồn: 152.

# T08 - Thay Thế Terminal Và Nhị Phân Hóa (Replace Terminals & Binarization)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T08 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Nhóm công việc | Thuật toán cốt lõi (Core Algorithm - CNF Transformation) |
| Hàm chính | `replace_terminals` (`replaceTerminals`), `binarize_productions` (`binarize`) |
| Kiểu kết quả | `ReplaceTerminalsResult`, `BinarizeResult`, `TerminalStepLog`, `BinarizeStepLog` |
| Nhánh GitHub | `feature/T08-terminal-binarization` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Hạn hoàn thành | 01/12/2026 |
| Trạng thái | Hoàn thành (100%) |
| Đầu ra bàn giao | `replaceTerminals`, `binarize`, unit tests, ví dụ minh họa, file `.md` |

---

## 2. Mục tiêu

Sau khi văn phạm CFG đã trải qua các bước giản lược (T04: khử $\varepsilon$, T06: khử unit, T07: khử ký hiệu vô ích), các luật sinh vẫn có thể có dạng hỗn hợp terminal với biến (ví dụ $S \to aAb$) hoặc vế phải dài hơn 2 ký hiệu (ví dụ $S \to ABCD$).

Mục tiêu của T08 là hoàn tất 2 bước cuối để đưa văn phạm về **Dạng chuẩn Chomsky (CNF)**:
1. **`replaceTerminals`**: Thay thế mọi ký hiệu kết thúc (terminal) xuất hiện trong vế phải dài ($\ge 2$ ký hiệu) bằng các biến trung gian duy nhất $T_a \to a$, đồng thời tái sử dụng biến đã tạo nếu cùng terminal.
2. **`binarize`**: Tách mọi luật có độ dài vế phải $> 2$ thành chuỗi các luật nhị phân có đúng 2 biến ở vế phải ($A \to X_1 B_1$, $B_1 \to X_2 B_2$, ...).
3. Sinh tên biến trung gian duy nhất, tuyệt đối không trùng với các biến hoặc terminal đã có.
4. Giữ nguyên ngôn ngữ sinh ra ($L(G') = L(G)$), loại bỏ luật trùng lặp, bảo toàn tính bất biến đầu vào (immutability) và ghi log chi tiết trước/sau.

---

## 3. Cơ sở lý thuyết & Ví dụ minh họa

### 3.1. Định nghĩa Dạng chuẩn Chomsky (CNF)

Một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ ở dạng chuẩn Chomsky nếu mọi luật sinh trong $P$ đều thuộc một trong các dạng:
- $A \to BC$ với $A, B, C \in V$ (vế phải gồm đúng 2 biến)
- $A \to a$ với $A \in V, a \in \Sigma$ (vế phải gồm đúng 1 terminal)
- $S \to \varepsilon$ (chỉ cho phép ở ký hiệu bắt đầu $S$ nếu $\varepsilon \in L(G)$)

### 3.2. Ví dụ minh họa từng bước

Xét văn phạm sau bước giản lược:
```text
S -> a A b a
A -> a
```

**Bước 1 — `replaceTerminals`:**
- Trong luật `S -> a A b a` (độ dài $4 \ge 2$), có 2 terminal là `a` và `b`:
  - Tạo `T_A -> a` (dùng lại cho cả 2 vị trí chứa `a`).
  - Tạo `T_B -> b`.
- Luật `A -> a` có độ dài $1$ nên giữ nguyên.
- Kết quả sau bước 1:
  ```text
  S -> T_A A T_B T_A
  A -> a
  T_A -> a
  T_B -> b
  ```

**Bước 2 — `binarize`:**
- Luật `S -> T_A A T_B T_A` có độ dài $4 > 2$, tách thành chuỗi nhị phân bằng biến phụ `B1`, `B2`:
  ```text
  S -> T_A B1
  B1 -> A B2
  B2 -> T_B T_A
  A -> a
  T_A -> a
  T_B -> b
  ```
- Mọi luật lúc này đều đúng dạng $A \to BC$ hoặc $A \to a$, đạt chuẩn CNF hoàn chỉnh.

---

## 4. Thiết kế giải thuật & Độ phức tạp

Toàn bộ thuật toán được cài đặt tại [`app/algorithms/cnf/binarize.py`](../../app/algorithms/cnf/binarize.py) và export tại [`app/algorithms/cnf/__init__.py`](../../app/algorithms/cnf/__init__.py).

### 4.1. Đảm bảo tên biến trung gian duy nhất

- Khởi tạo tập `used_symbols = set(grammar.variables) | set(grammar.terminals)`.
- Với `replaceTerminals`: tạo tên gợi nhớ `T_<UPPER>` (hoặc `T_SYM` nếu là ký tự đặc biệt). Nếu tên đã nằm trong `used_symbols` (ví dụ `T_A` đã tồn tại từ trước), tự động tăng hậu tố `T_A_1`, `T_A_2`, ... cho đến khi duy nhất.
- Với `binarize`: dùng bộ đếm sinh `B1`, `B2`, ..., bỏ qua mọi tên đã có trong `used_symbols`.

### 4.2. Độ phức tạp thuật toán

Gọi $|P|$ là số luật sinh ban đầu và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải các luật sinh:
- **`replaceTerminals`**: Duyệt qua từng ký hiệu trong mọi vế phải, tra cứu/tạo biến trong `dict` và `set` mất $O(1)$ $\implies$ **Thời gian $O(L)$**, **Không gian $O(|P| + L)$**.
- **`binarize`**: Với mỗi luật độ dài $k > 2$, tách thành $k - 1$ luật nhị phân và tạo $k - 2$ biến mới $\implies$ **Thời gian $O(L)$**, **Không gian $O(L)$**.

---

## 5. Kịch bản kiểm thử & Kết quả

Bộ kiểm thử được đặt tại [`tests/test_cnf_binarize.py`](../../tests/test_cnf_binarize.py) gồm 17 test cases:

| STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| 1 | `test_replace_terminals_mixed_and_reuse` | Thay terminal xen biến và tái sử dụng biến trung gian | PASSED |
| 2 | `test_replace_terminals_name_collision` | Tránh trùng khi `T_A` đã tồn tại sẵn trong văn phạm | PASSED |
| 3 | `test_replace_terminals_multichar_and_symbols` | Terminal nhiều ký tự (`id`) và ký tự đặc biệt (`+`) | PASSED |
| 4 | `test_binarize_long_production` | Binarize luật dài 4 biến thành chuỗi nhị phân chuẩn CNF | PASSED |
| 5 | `test_binarize_name_collision_with_existing_b1_b2` | Tránh trùng khi `B1`, `B2` đã tồn tại sẵn | PASSED |
| 6 | `test_already_cnf_grammar_unchanged` | Grammar đã đúng CNF giữ nguyên không tạo biến thừa | PASSED |
| 7 | `test_small_grammar_with_epsilon` | Grammar nhỏ `S -> a \| ε` giữ nguyên hoàn toàn | PASSED |
| 8 | `test_immutability_and_idempotence` | Bảo toàn grammar gốc và chạy lặp 2 lần không đổi | PASSED |
| 9 | `test_invalid_input_raises_type_error` | Ném `TypeError` với `None`, chuỗi, số, list (4 cases) | PASSED |
| 10 | `test_aliases_and_json_logs` | Kiểm tra alias và xuất log JSON đầy đủ | PASSED |
| 11 | `test_undeclared_rhs_symbol_raises_value_error` | Báo lỗi `ValueError` khi RHS chứa ký hiệu chưa khai báo | PASSED |
| 12 | `test_detailed_logs_and_json_serialization` | Kiểm tra `grammar_before`, `grammar_after`, `added/removed_rules`, `terminal_map`, JSON | PASSED |
| 13 | `test_empty_grammar_and_variables_without_productions` | Grammar rỗng `V={S, A}, P={}` không crash, không tự tạo biến/luật | PASSED |
| 14 | `test_multiple_long_rules_shared_terminals_and_unique_binarize_vars` | Nhiều luật dài cùng grammar tái sử dụng biến terminal và sinh `B_i` duy nhất | PASSED |
| 15 | `test_special_terminals_collision_t_sym` | Hai terminal đặc biệt `+`, `*` cùng base `T_SYM` sinh `T_SYM` và `T_SYM_1` | PASSED |
| 16 | `test_full_cnf_pipeline_integration` | Tích hợp toàn pipeline `parseGrammar -> T04 -> T06 -> T07 -> T08` (3 cases) | PASSED |

### Kết quả chạy Pytest thực tế

```powershell
.\.venv\Scripts\pytest.exe tests/test_cnf_binarize.py -v
```

```text
============================= 21 passed in 1.15s ==============================
```

Toàn bộ test suite dự án (`.\.venv\Scripts\pytest.exe -q`): **442 passed** (đã đồng bộ sau PR #15 bỏ key rỗng `productions={}` và PR #16 hoàn thiện T09 `validateCNF`).

### Minh chứng & Pull Request

- **PR #12 (`feature/T08-terminal-binarization` $\to$ `develop`):** Đã merge tại commit `c3a7853`.
- **PR #13 (`fix/T06-T08-sync` $\to$ `develop`):** Đã merge tại commit `4548098`.
- **Thư mục ảnh minh chứng:** `docs/contributions/TV3/evidence/T08/`

![T08 tests 21 passed](../contributions/TV3/evidence/T08/01-t08-tests-21-passed.png)

![All tests 442 passed](../contributions/TV3/evidence/T08/02-all-tests-442-passed.png)

![PR #12 and PR #13 merged](../contributions/TV3/evidence/T08/03-pr12-pr13-merged.png)

![GitHub Actions passed](../contributions/TV3/evidence/T08/04-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Tại sao phải chạy `replaceTerminals` trước `binarize` (hoặc ngược lại có được không)?**
   - Chạy `replaceTerminals` trước giúp mọi ký hiệu trong vế phải dài đều trở thành biến, sau đó `binarize` chỉ việc tách chuỗi thuần biến thành các cặp 2 biến. Nếu làm ngược lại cũng ra kết quả tương đương, nhưng làm `replaceTerminals` trước giúp cấu trúc log trực quan hơn khi hiển thị cho người học.
2. **Tại sao phải tái sử dụng biến trung gian `T_a`?**
   - Nếu mỗi lần gặp terminal `a` lại tạo một biến mới (`T_a1 -> a`, `T_a2 -> a`, ...), số lượng biến và số luật sinh sau CNF sẽ phình to không cần thiết, làm chậm bước quy hoạch động CYK ($O(n^3 \cdot |P|)$).
3. **Cách đảm bảo không bao giờ trùng tên biến trung gian?**
   - Khởi tạo tập `used_symbols` từ hợp của `grammar.variables` và `grammar.terminals`, sau đó mọi biến mới sinh ra đều được kiểm tra tránh tập này và cập nhật ngay vào `used_symbols`.


<a id="source-09"></a>

## Nguồn 09 - T09 - TV2

- Tài liệu gốc: [T09-cnf-validator.md](../contributions/TV2/T09-cnf-validator.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV2/T09-cnf-validator.md).
- Nhánh chính: `feature/T09-cnf-validator`.
- PR liên quan: [#14](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/14), [#16](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/16).
- Số dòng nguồn: 353.

# T09 - CNF Validator và Diagnostics (`validateCNF`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T09 |
| Người thực hiện | Phạm Đăng Khôi - TV2 |
| Nhóm công việc | Thuật toán cốt lõi (CFG -> CNF) |
| Hàm / lớp chính | `validate_cnf` (`validateCNF`), `CNFViolationCode`, `CNFViolation`, `CNFRuleCheck`, `ValidateCNFResult` |
| Nhánh GitHub | `feature/T09-cnf-validator` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | **R09** (TV2 viết chính), góp phần vào **R10** (tổng hợp pipeline CFG -> CNF) |
| Đầu ra bàn giao | `app/algorithms/cnf/validate_cnf.py`, re-export `__init__.py`, `tests/test_validate_cnf.py`, bảng điều kiện CNF và file `.md` |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Xây dựng bộ kiểm chứng tự động `validateCNF(grammar)` xác nhận một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ có đạt **Dạng chuẩn Chomsky (CNF)** hay không trước khi đưa vào bước lập chỉ mục luật (T11) và thuật toán CYK (T13/T14).
- Kiểm tra chi tiết **từng luật sinh** và báo lỗi theo cấu trúc rõ ràng: mã vi phạm (`code`), luật vi phạm (`rule`), lý do (`message`), gợi ý khắc phục (`suggestion`) và bước pipeline cần chạy (`fix_step`).
- Đảm bảo không sửa đổi `Grammar` đầu vào, kết quả chạy lặp luôn giống nhau (deterministic) và chuyển đổi trực tiếp sang JSON (`to_dict()`).

### 2.2. Phạm vi

- **Trong phạm vi T09:** Cài đặt `app/algorithms/cnf/validate_cnf.py`, export trong `app/algorithms/cnf/__init__.py`, viết 53 test case trong `tests/test_validate_cnf.py` (kèm test tích hợp pipeline T04 -> T08) và tài liệu `T09-cnf-validator.md`. *(Bản gốc PR #14 gồm 46 test; bổ sung thêm 7 test ở `fix/T09-validator-strict` theo review của nhóm trưởng.)*
- **Ngoài phạm vi T09:** Không sửa mã nguồn thuật toán của các task khác (T02–T08); không dựng chỉ mục CNF (T11) và chưa ghép bộ log tổng hợp toàn pipeline (T12).

---

## 3. Cơ sở lý thuyết và Bảng điều kiện CNF

Một văn phạm phi ngữ cảnh $G = (V, \Sigma, P, S)$ ở **Dạng chuẩn Chomsky (CNF)** khi mọi luật sinh $A \to \alpha \in P$ đều thỏa một trong ba dạng chuẩn sau:

| Dạng luật | Ký hiệu | Điều kiện hợp lệ | Nhãn `form` trong `CNFRuleCheck` | Ví dụ hợp lệ |
|---|---|---|---|---|
| Luật nhị phân | $A \to BC$ | $A, B, C \in V$, độ dài vế phải bằng 2 | `"A -> BC"` | `S -> A B`, `B1 -> T_ID T_NUM` |
| Luật sinh terminal | $A \to a$ | $A \in V$, $a \in \Sigma$, độ dài vế phải bằng 1 | `"A -> a"` | `A -> a`, `T_ID -> id` |
| Ngoại lệ chuỗi rỗng | $S \to \varepsilon$ | $A = S$ (start symbol), $\alpha = \varepsilon$ (`()`), và **$S$ không xuất hiện ở vế phải** của bất kỳ luật nào | `"S -> ε"` | `S0 -> ε` (khi `S0` không ở vế phải) |

### Quy ước thiết kế cho 2 trường hợp biên

1. **Ký hiệu bắt đầu $S$ xuất hiện ở vế phải (chuẩn Hopcroft vs Sipser):**
   - Trong tài liệu của Hopcroft, Motwani & Ullman [2], luật $S \to SA$ **vẫn hợp lệ** nếu văn phạm **không có** $S \to \varepsilon$. Chỉ khi tồn tại đồng thời $S \to \varepsilon$ và $S$ nằm ở vế phải thì mới có nguy cơ sinh $\varepsilon$ ở giữa dẫn xuất, nên validator báo lỗi `START_ON_RHS_WITH_EPSILON`.
   - Khác biệt với chuẩn Sipser chặt [1] (cấm $S$ ở vế phải trong mọi trường hợp): pipeline của nhóm áp dụng thống nhất chuẩn **Hopcroft** ở cả `removeEpsilon` (T04) lẫn `validateCNF` (T09) — chỉ sinh `S0` khi $S \in \text{nullable}$ **và** $S$ xuất hiện ở vế phải, nên vừa giữ văn phạm CNF gọn nhất vừa đảm bảo $\varepsilon \in L(G)$ an toàn cho CYK.
2. **Văn phạm rỗng / ngôn ngữ rỗng ($P = \emptyset$):**
   - Ví dụ `Grammar()` hoặc kết quả `removeUseless` của văn phạm chu trình `S -> A, A -> B, B -> A` (`V = {S}, P = {}`).
   - Validator trả `is_cnf = True` (vì không có luật nào vi phạm dạng CNF) kèm cảnh báo rõ trong `warnings` để bước CYK phía sau vẫn xử lý an toàn và kết luận *Rejected*.

---

## 4. Bảng mã vi phạm (`CNFViolationCode`)

| STT | Mã vi phạm | Cấp kiểm tra | Điều kiện phát hiện | `fix_step` gợi ý | Gợi ý khắc phục |
|---:|---|---|---|---|---|
| 1 | `INVALID_LHS` | Theo luật | `lhs ∉ V` | `parseGrammar` | Vế trái phải là biến hợp lệ trong tập `V` |
| 2 | `UNDECLARED_SYMBOL` | Theo luật | Có ký hiệu `s` trong `rhs` với `s ∉ V ∪ Σ` | `parseGrammar` | Khai báo đủ biến và terminal trước khi kiểm chứng |
| 3 | `INVALID_START_SYMBOL` | Cấp grammar (`rhs=None`) | `start_symbol` rỗng/sai kiểu, hoặc `(|P| > 0` hay `V ≠ ∅)` mà `S ∉ V` | `parseGrammar` | Kiểm tra lại `start_symbol` hoặc khai báo luật cho `S` |
| 4 | `OVERLAPPING_SYMBOL_SETS` | Cấp grammar (`rhs=None`) | Tập biến và tập terminal giao nhau (`V ∩ Σ ≠ ∅`) | `parseGrammar` | Tách biệt hoàn toàn tên biến và tên terminal ($V \cap \Sigma = \emptyset$) |
| 5 | `EPSILON_NOT_START` | Theo luật | `rhs == ()` và `lhs != S` | `removeEpsilon` | Khử luật sinh $\varepsilon$ ở các biến khác `S` |
| 6 | `START_ON_RHS_WITH_EPSILON` | Theo luật | `lhs == S`, `rhs == ()` và `S` nằm ở vế phải luật khác (hoặc chính nó) | `addFreshStart` | Tạo ký hiệu bắt đầu mới (`S0`) không xuất hiện ở vế phải |
| 7 | `UNIT_PRODUCTION` | Theo luật | `len(rhs) == 1` và `rhs[0] ∈ V` | `removeUnit` | Khử luật đơn vị `A -> B` bằng unit-closure |
| 8 | `TERMINAL_IN_BINARY` | Theo luật | `len(rhs) == 2` và có terminal (`aB`, `Ab`, `ab`) | `replaceTerminals` | Thay terminal bằng biến trung gian `T -> a` |
| 9 | `LONG_RHS` | Theo luật | `len(rhs) >= 3` *(kiểm tra độc lập ngay cả khi có `UNDECLARED_SYMBOL`)* | `binarize` *(hoặc `replaceTerminals` nếu còn terminal)* | Nếu còn terminal thì chạy `replaceTerminals` trước, rồi chạy `binarize` |

Ngoài 9 lỗi trên, `warnings` ghi nhận 2 tình huống không làm `is_cnf = False`:
- Văn phạm không có luật sinh nào (`total_rules == 0`).
- Có biến thuộc `V` nhưng chưa có luật sinh (gợi ý chạy `removeUseless`).

---

## 5. Thiết kế giải thuật và Độ phức tạp

### 5.1. Cấu trúc dữ liệu trả về

Cài đặt tại [validate_cnf.py](../../app/algorithms/cnf/validate_cnf.py), re-export qua [`__init__.py`](../../app/algorithms/cnf/__init__.py):

- `CNFViolationCode(StrEnum)`: 9 mã vi phạm dạng chuỗi, tương thích Python 3.11+.
- `CNFViolation`: `code`, `lhs`, `rhs` (`Production | None`), `message`, `suggestion`, `fix_step`, `to_dict()`.
- `CNFRuleCheck`: `lhs`, `rhs`, `form`, `codes`, property `is_valid`, `to_dict()`.
- `ValidateCNFResult`: `is_cnf`, `violations`, `rule_checks`, `warnings`, `summary`, `to_dict()` (kèm `"step": "validate_cnf"` để tích hợp T12).
- Bất biến của `summary`:
  - `valid_rules == binary_rules + terminal_rules + start_epsilon_rules`
  - `valid_rules + invalid_rules == total_rules`
  - `violation_count == len(violations)` (có thể lớn hơn `invalid_rules` nếu 1 luật có 2 lỗi hoặc có lỗi cấp grammar `INVALID_START_SYMBOL`).

### 5.2. Pseudocode

```text
function validate_cnf(G):
    if G is not Grammar:
        raise TypeError

    S <- G.start_symbol
    known <- G.variables ∪ G.terminals
    has_start_eps <- (S is str) and (ε in G.get_productions(S))
    rules_with_start <- all rules (A -> alpha) sorted where S in alpha if has_start_eps else []
    violations <- [], rule_checks <- [], warnings <- []

    if S not str or S.strip() == "" or ((|P| > 0 or V != ∅) and S not in G.variables):
        add INVALID_START_SYMBOL(lhs=S, rhs=None) to violations

    if G.variables ∩ G.terminals != ∅:
        add OVERLAPPING_SYMBOL_SETS(rhs=None) to violations

    for each lhs in sorted(G.productions.keys()):
        for each rhs in sorted(G.productions[lhs]):
            codes <- []
            form <- "invalid"

            if lhs not in G.variables:
                append INVALID_LHS to codes and violations

            undeclared <- unique symbols in rhs not in known
            if undeclared is not empty:
                append UNDECLARED_SYMBOL to codes and violations

            if len(rhs) >= 3:
                append LONG_RHS (fix_step = "replaceTerminals" if any terminal in rhs else "binarize")
            else if undeclared is empty:
                if len(rhs) == 0:
                    if lhs != S:
                        append EPSILON_NOT_START
                    else if rules_with_start is not empty:
                        append START_ON_RHS_WITH_EPSILON
                    else:
                        form <- "S -> ε"
                else if len(rhs) == 1:
                    if rhs[0] in G.terminals:
                        form <- "A -> a"
                    else:
                        append UNIT_PRODUCTION
                else if len(rhs) == 2:
                    if rhs[0] in G.variables and rhs[1] in G.variables:
                        form <- "A -> BC"
                    else:
                        append TERMINAL_IN_BINARY

            if codes is not empty:
                form <- "invalid"
                invalid_rules += 1
            else:
                increment counter matching form

            append CNFRuleCheck(lhs, rhs, form, codes) to rule_checks

    collect warnings (empty grammar, variables without rules)
    return ValidateCNFResult(is_cnf=(len(violations) == 0), ...)
```

### 5.3. Độ phức tạp

Gọi $|P|$ là số luật sinh và $L = \sum_{(A \to \alpha) \in P} |\alpha|$ là tổng độ dài vế phải:
- **Kiểm tra từng luật & tìm `rules_with_start`:** mỗi ký hiệu ở vế phải được duyệt hằng số lần, tra cứu tập hợp `set` trung bình $O(1)$ $\implies$ **$O(L)$**.
- **Sắp xếp để kết quả xác định (`sorted`):** **$O(|P| \log |P|)$** (nhờ vậy output JSON luôn giống nhau giữa các lần chạy).
- **Tổng thời gian:** **$O(|P| \log |P| + L)$**.
- **Không gian phụ:** **$O(|P| + L)$** để lưu `rule_checks`, `violations` và chuỗi định dạng luật.

---

## 6. Ví dụ Input / Output JSON thực tế

Với văn phạm đầu vào:

```text
S -> a S b | A | ε
A -> B | ε
B -> b
```

Output thực tế của `validateCNF(grammar).to_dict()`:

```json
{
  "step": "validate_cnf",
  "is_cnf": false,
  "summary": {
    "total_rules": 6,
    "valid_rules": 1,
    "binary_rules": 0,
    "terminal_rules": 1,
    "start_epsilon_rules": 0,
    "invalid_rules": 5,
    "violation_count": 5
  },
  "violations": [
    {
      "code": "EPSILON_NOT_START",
      "lhs": "A",
      "rhs": [],
      "rule": "A -> ε",
      "message": "Luật A -> ε không hợp lệ vì 'A' không phải ký hiệu bắt đầu 'S'.",
      "suggestion": "Chạy bước removeEpsilon để khử các luật sinh ε ở biến khác start.",
      "fix_step": "removeEpsilon"
    },
    {
      "code": "UNIT_PRODUCTION",
      "lhs": "A",
      "rhs": ["B"],
      "rule": "A -> B",
      "message": "Luật A -> B là luật đơn vị (vế phải chỉ gồm 1 biến).",
      "suggestion": "Chạy bước removeUnit để thay thế luật đơn vị bằng unit-closure.",
      "fix_step": "removeUnit"
    },
    {
      "code": "START_ON_RHS_WITH_EPSILON",
      "lhs": "S",
      "rhs": [],
      "rule": "S -> ε",
      "message": "Văn phạm có S -> ε nhưng 'S' vẫn xuất hiện ở vế phải: S -> a S b.",
      "suggestion": "Chạy addFreshStart (hoặc removeEpsilon) để tạo ký hiệu bắt đầu mới không xuất hiện ở vế phải.",
      "fix_step": "addFreshStart"
    },
    {
      "code": "UNIT_PRODUCTION",
      "lhs": "S",
      "rhs": ["A"],
      "rule": "S -> A",
      "message": "Luật S -> A là luật đơn vị (vế phải chỉ gồm 1 biến).",
      "suggestion": "Chạy bước removeUnit để thay thế luật đơn vị bằng unit-closure.",
      "fix_step": "removeUnit"
    },
    {
      "code": "LONG_RHS",
      "lhs": "S",
      "rhs": ["a", "S", "b"],
      "rule": "S -> a S b",
      "message": "Vế phải có độ dài 3 (> 2) và vẫn còn terminal.",
      "suggestion": "Chạy replaceTerminals để thay terminal bằng biến trung gian, sau đó chạy binarize để tách về độ dài 2.",
      "fix_step": "replaceTerminals"
    }
  ],
  "rule_checks": [
    {"lhs": "A", "rhs": [], "rule": "A -> ε", "form": "invalid", "is_valid": false, "codes": ["EPSILON_NOT_START"]},
    {"lhs": "A", "rhs": ["B"], "rule": "A -> B", "form": "invalid", "is_valid": false, "codes": ["UNIT_PRODUCTION"]},
    {"lhs": "B", "rhs": ["b"], "rule": "B -> b", "form": "A -> a", "is_valid": true, "codes": []},
    {"lhs": "S", "rhs": [], "rule": "S -> ε", "form": "invalid", "is_valid": false, "codes": ["START_ON_RHS_WITH_EPSILON"]},
    {"lhs": "S", "rhs": ["A"], "rule": "S -> A", "form": "invalid", "is_valid": false, "codes": ["UNIT_PRODUCTION"]},
    {"lhs": "S", "rhs": ["a", "S", "b"], "rule": "S -> a S b", "form": "invalid", "is_valid": false, "codes": ["LONG_RHS"]}
  ],
  "warnings": []
}
```

---

## 7. Kiểm thử và kết quả thực tế

### 7.1. Môi trường thực thi

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`

### 7.2. Lệnh chạy

```powershell
# Chạy riêng bộ test T09
.venv\Scripts\python.exe -m pytest tests/test_validate_cnf.py -v

# Chạy toàn bộ bộ test dự án
.venv\Scripts\python.exe -m pytest -v
```

### 7.3. Bảng tổng hợp kết quả toàn dự án

| File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
|---|---|---:|---:|---:|---:|
| `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |
| `tests/test_parser.py` | T02 (TV5) | 46 | 46 | 0 | — |
| `tests/test_parser_errors.py` | T03 (TV5) | 60 | 60 | 0 | — |
| `tests/test_remove_epsilon.py` | T04 (TV2) | 52 | 52 | 0 | — |
| `tests/test_parser_epsilon.py` | T05 (TV2) | 80 | 80 | 0 | — |
| `tests/test_cnf_unit.py` | T06 (TV3) | 20 | 20 | 0 | — |
| `tests/test_remove_useless.py` | T07 (TV5) | 70 | 70 | 0 | — |
| `tests/test_cnf_binarize.py` | T08 (TV3) | 21 | 21 | 0 | — |
| `tests/test_tokenizer_cnf_sync.py` | Fix đồng bộ (PR #15, TV2) | 36 | 36 | 0 | — |
| **`tests/test_validate_cnf.py`** | **T09 (TV2)** | **53** | **53** | **0** | **0.41s** |
| **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T09 + PR #15** | **442** | **442** | **0** | **0.71s** |

> *Ghi chú:* Thời gian chạy trong bảng chỉ mang tính tham khảo. Thời gian chạy phụ thuộc cấu hình máy và môi trường Python. *(Mốc lịch sử: khi merge PR #14 của T09 là **399/399** với 46 test T09; sau khi merge PR #15 `fix/tokenizer-cnf-consistency` là **435/435**; sau bản siết chặt review `fix/T09-validator-strict` là **442/442** với 53 test T09.)*

*(Lỗi nhỏ phát hiện trong lần chạy đầu: `test_deterministic_output` dùng biến `C` ở vế phải nhưng quên khai báo dòng `C -> c`, khiến `parseGrammar` báo `UNDEFINED_VARIABLE`. Sau khi thêm `C -> c`, cả 46/46 test T09 và 399/399 test toàn dự án đều PASS.)*

### 7.4. Ma trận kiểm thử T09 (`tests/test_validate_cnf.py` - 53 test)

| Nhóm kiểm thử | Số test | Kịch bản chính | Expected | Actual | Trạng thái |
|---|---:|---|---|---|---|
| `TestValidCNF` | 9 | CNF chuẩn `A->BC`/`A->a`; `S0->ε` không ở RHS; chỉ có `S0->ε`; terminal `id`/`num` + biến `T_ID`/`B1`; `S->SA\|a` (Hopcroft); `Grammar()` rỗng; `V={S}, P={}` và `P={"S": set()}`; biến thừa không có luật | `is_cnf=True`, `violations=[]`, có `warnings` đúng trường hợp rỗng / biến trống | 9/9 khớp | **PASS** |
| `TestCNFViolations` | 24 | Đủ 9 mã lỗi (gồm `OVERLAPPING_SYMBOL_SETS` cho $V \cap \Sigma \neq \emptyset$); `START_ON_RHS_WITH_EPSILON` (1 luật & rút gọn > 3 luật); `UNIT_PRODUCTION` (`S->A`, `S->S`); `TERMINAL_IN_BINARY` (`aB`, `Ab`, `ab`, `id num`); `LONG_RHS` thuần biến vs có terminal; `UNDECLARED_SYMBOL` (lọc trùng, tách độc lập `LONG_RHS` trên `S->AZa`, không đoán `UNIT_PRODUCTION` trên `S->Z`); `INVALID_LHS` + `LONG_RHS`; `INVALID_START_SYMBOL` kể cả khi `P={}` (`""`, `"   "`, `S∉V`, `None`); tối ưu bỏ qua quét `rules_with_start` khi không có `S->ε` | `is_cnf=False`, đúng mã `CNFViolationCode`, đúng `fix_step`, `summary` nhất quán | 24/24 khớp | **PASS** |
| `TestMultipleViolations` | 2 | Văn phạm có 5 lỗi khác nhau cùng lúc; kiểm tra bất biến `summary` | Trả đủ 5 lỗi theo thứ tự sorted, `valid_rules + invalid_rules == total_rules` | 2/2 khớp | **PASS** |
| `TestValidateCNFContract` | 9 | Input sai kiểu (`None`, `str`, `int`, `dict`, `list`); bất biến `deepcopy`; chạy lặp 3 lần determinism; `json.dumps` (gồm `rhs=None`); alias `validateCNF is validate_cnf` | `TypeError` với input sai; không mutate; JSON hợp lệ | 9/9 khớp | **PASS** |
| `TestCNFPipelineValidation` | 9 | 7 grammar chạy trọn pipeline T04->T08 rồi `validateCNF`; kiểm tra **từng bước** lỗi biến mất đúng thứ tự trên `S->ASA\|aB, A->B\|S, B->b\|ε`; chu trình ngôn ngữ rỗng `S->A->B->A` | Sau mỗi bước hết đúng mã lỗi tương ứng; cuối pipeline `is_cnf=True` | 9/9 khớp | **PASS** |

---

## 8. Hạn chế và lưu ý tích hợp

1. **Chỉ kiểm tra cú pháp dạng chuẩn CNF:** `validateCNF` kiểm tra từng luật có thuộc `A -> BC`, `A -> a`, `S -> ε` hay không; nó **không** chứng minh văn phạm sau biến đổi sinh cùng ngôn ngữ với văn phạm gốc ($L(G') = L(G)$). Việc đối chiếu ngôn ngữ thuộc bộ test tích hợp (T05, T15, T16).
2. **Khác biệt Hopcroft vs Sipser:** Hiện chấp nhận $S$ ở vế phải khi không có $S \to \varepsilon$. Nếu cần chuyển sang chuẩn Sipser chặt, chỉ cần bổ sung điều kiện kiểm tra `start in rhs` cho mọi luật nhị phân.
3. **Lưu ý khi rà soát T06 & T08 (phục vụ T12 / T23):**
   - Trong `binarize.py` (T08), tên biến trung gian `T_A`, `T_SYM_1` có dấu gạch dưới `_` *(đã merge vào `develop` qua **PR #15** `fix/tokenizer-cnf-consistency`: mở rộng regex `VARIABLE` trong `tokenizer.py` thành `[A-Z][0-9]*(?:_[A-Z0-9]+)*'*`, giúp round-trip CNF dạng text qua `parseGrammar` thành công).*
   - `binarize.py` chưa chia sẻ hậu tố chung giữa các luật dài nên số biến `B_i` có thể tăng đáng kể (cần theo dõi trong thực nghiệm T23).
   - Trong `remove_unit.py` (T06), dòng log Bước 4 dùng `"".join(rhs)` nên terminal nhiều ký tự như `("id", "num")` hiển thị dính thành `"idnum"` (chỉ ảnh hưởng chuỗi log).
4. **Hợp đồng cho các task kế tiếp:**
   - **T11 (`buildCNFIndex`):** có thể gọi `res = validateCNF(grammar)` ở đầu hàm; nếu `not res.is_cnf` thì ném `ValueError` kèm danh sách `res.violations`.
   - **T12 (`cnf_diagnostics`):** dùng trực tiếp `validateCNF(grammar).to_dict()` (đã có khóa `"step": "validate_cnf"` và `"summary"`).
   - **T15 (`test_cnf`):** thay thế helper kiểm tra CNF cục bộ bằng `validateCNF` chính thức.

---

## 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. Ba điều kiện của Dạng chuẩn Chomsky và lý do cần điều kiện phụ "$S$ không xuất hiện ở vế phải khi có $S \to \varepsilon$".
2. So sánh chuẩn Hopcroft (đang cài thống nhất ở T04 và T09) với chuẩn Sipser chặt; giải thích vì sao chỉ cần tạo `S0` khi $S \in \text{nullable}$ và $S$ xuất hiện ở vế phải.
3. Lý do coi văn phạm rỗng / ngôn ngữ rỗng ($P = \emptyset$) là `is_cnf = True` kèm `warnings` thay vì báo lỗi.
4. Giải thích cách `validateCNF` phân biệt `fix_step` cho luật dài `len(rhs) >= 3` (`replaceTerminals` khi còn terminal vs `binarize` khi thuần biến).
5. Cách xử lý khi một luật có nhiều lỗi đồng thời (ví dụ `INVALID_LHS` + `LONG_RHS`) và lý do `violation_count` có thể lớn hơn `invalid_rules`.
6. Phân tích độ phức tạp $O(|P| \log |P| + L)$ và lý do phải sắp xếp `sorted` trước khi duyệt.

---

## 10. Minh chứng

- [x] Ảnh chụp terminal chạy riêng bộ test T09 (`pytest tests/test_validate_cnf.py -v` - **46 passed**):

  ![T09 task tests passed](../contributions/TV2/evidence/T09/t09-task-tests-passed.png)

- [x] Ảnh chụp terminal chạy toàn dự án (`pytest -v` - **399 passed**):

  ![T09 all tests passed](../contributions/TV2/evidence/T09/t09-all-tests-passed.png)

- [ ] Ảnh xác nhận GitHub Actions (`CI / test` và `CI / docker-build`) xanh (`evidence/T09/t09-ci-green.png`, *bổ sung sau khi CI chạy xong trên PR*).
- [x] Link Pull Request nhánh `feature/T09-cnf-validator` vào `develop` (đã merge): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/14

---

## 11. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages - Chomsky Normal Form).
3. Giáo trình & Slide học phần *Ngôn ngữ hình thức* - Chương *Văn phạm phi ngữ cảnh* (`Chuong4_FCG.pdf`, `van-pham-phi-ngu-canh.pdf`, tài liệu lưu hành nội bộ môn học).
4. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 08/12/2026).
5. Tài liệu đóng góp nội bộ của nhóm: `T04-remove-epsilon.md` (TV2), `T06-remove-unit.md` (TV3), `T07-remove-useless.md` (TV5), `T08-terminal-binarization.md` (TV3).

---

## 12. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát tích hợp pipeline T01–T08, đề xuất danh mục mã lỗi `CNFViolationCode`, viết khung code `validate_cnf.py`, bộ test `test_validate_cnf.py` và biên tập tài liệu Markdown.
- **Phần tự kiểm chứng:** Đã trực tiếp kiểm tra các quy ước thiết kế (chuẩn Hopcroft, xử lý văn phạm rỗng, $V \cap \Sigma = \emptyset$), chạy `pytest` xác nhận **53/53 test T09** và **442/442 test toàn dự án** đều PASS, đối chiếu ví dụ JSON thực tế và nắm rõ logic để bảo vệ.


<a id="source-10"></a>

## Nguồn 10 - T10 - TV3

- Tài liệu gốc: [T10-cfg-input-ui.md](../contributions/TV3/T10-cfg-input-ui.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV3/T10-cfg-input-ui.md).
- Nhánh chính: `feature/T10-cfg-input-ui`.
- PR liên quan: [#18](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/18), [#19](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/19), [#23](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/23), [#24](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/24), [#43](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/43).
- Số dòng nguồn: 130.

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

- [`app/routes.py`](../../app/routes.py): Bổ sung API `POST /api/parse`, `POST /api/cnf` (chạy pipeline T04 $\to$ T06 $\to$ T07 $\to$ T08 $\to$ T09), `POST /api/cyk`.
- [`app/templates/index.html`](../../app/templates/index.html): Giao diện Input Panel và Result Panel.
- [`app/static/css/style.css`](../../app/static/css/style.css): Style cho line-numbered editor, highlight dòng lỗi, error list, syntax guide và responsive layout.
- [`app/static/js/app.js`](../../app/static/js/app.js): Logic nạp ví dụ, đồng bộ số dòng, chèn ký hiệu, validate client, gọi `fetch` API, click-to-focus dòng lỗi và render kết quả.
- [`tests/test_input_ui.py`](../../tests/test_input_ui.py): 10 test cases kiểm thử HTML Input Panel và 3 API endpoints.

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

![Giao diện phân tích CFG và lời giải CNF phần 1](../contributions/TV3/evidence/T10/01-ui-parse-cnf_1.png)

![Giao diện lời giải chuyển đổi CNF phần 2](../contributions/TV3/evidence/T10/01-ui-parse-cnf_2.png)

![Giao diện báo lỗi cú pháp nhiều dòng](../contributions/TV3/evidence/T10/02-ui-multiline-errors.png)

![Kết quả chạy test T10 passed](../contributions/TV3/evidence/T10/03-t10-tests-passed.png)

![Giao diện responsive trên màn hình mobile 390x844](../contributions/TV3/evidence/T10/04-ui-mobile-390x844.png)

![PR #18 đã merge vào develop](../contributions/TV3/evidence/T10/05-pr18-merged.png)

![GitHub Actions CI xanh](../contributions/TV3/evidence/T10/06-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Tại sao cần validate cả ở client lẫn server?**
   - Validate ở client phản hồi tức thì khi thiếu trường bắt buộc (không tốn request mạng), còn validate ở server dùng trực tiếp `parseGrammar` (T02/T03) để đảm bảo quy tắc cú pháp CFG, mã lỗi và vị trí dòng/cột luôn thống nhất 100% với lõi thuật toán.
2. **Làm sao giữ lại input và nhảy đúng dòng lỗi khi người dùng sửa?**
   - Form sử dụng `event.preventDefault()` kết hợp `fetch()` bất đồng bộ thay vì reload trang, nên nội dung textarea không bao giờ bị xóa. Khi click vào một lỗi ở dòng `L`, JS tính offset ký tự đầu dòng `L` trong chuỗi `textarea.value` rồi gọi `setSelectionRange` và cập nhật `scrollTop`.


<a id="source-11"></a>

## Nguồn 11 - T11 - TV1

- Tài liệu gốc: [T11-cnf-rule-index.md](../contributions/TV1/T11-cnf-rule-index.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T11-cnf-rule-index.md).
- Nhánh chính: `feature/T11-cnf-rule-index`.
- PR liên quan: [#20](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/20), [#22](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/22).
- Số dòng nguồn: 208.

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

![T11 - 24 test passed](../contributions/TV1/evidence/T11/01-t11-tests-passed.png)

### Toàn bộ test dự án

![Toàn bộ dự án - 816 test passed](../contributions/TV1/evidence/T11/02-all-tests-passed.png)


<a id="source-12"></a>

## Nguồn 12 - T12 - TV2

- Tài liệu gốc: [T12-cnf-diagnostics.md](../contributions/TV2/T12-cnf-diagnostics.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV2/T12-cnf-diagnostics.md).
- Nhánh chính: `feature/T12-cnf-diagnostics`.
- PR liên quan: [#21](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/21).
- Số dòng nguồn: 316.

# T12 - Log và Chẩn đoán từng bước cho Pipeline CFG → CNF (`cnf_diagnostics`)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T12 |
| Người thực hiện | Phạm Đăng Khôi - TV2 |
| Nhóm công việc | Thuật toán / Diagnostics (CFG -> CNF) |
| Module / hàm chính | `app/algorithms/cnf/diagnostics.py`: `DiagnosticRuleChange`, `CNFStepDiagnostic`, `CNFPipelineTrace`, `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`, `run_cnf_pipeline_with_trace` (`traceCNFPipeline`), `convert_cfg_text_to_cnf_with_trace` |
| Nhánh GitHub | `feature/T12-cnf-diagnostics` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Đầu ra bàn giao | Module trace & diagnostics, bộ test bất biến input (snapshot/`deepcopy`), ví dụ log JSON thực tế và tài liệu `.md` nêu hạn chế |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Thiết kế **cấu trúc log và chẩn đoán thống nhất** cho mọi bước trong chuỗi chuyển đổi CFG → CNF gồm: văn phạm đầu vào (`input_grammar`), văn phạm đầu ra (`output_grammar`), số luật trước/sau (`rule_count_before`, `rule_count_after`, `rule_delta`), danh sách luật thêm/xóa kèm nguyên nhân (`added_rules`, `removed_rules`), cảnh báo (`warnings`), vi phạm (`violations`) và metadata chuyên biệt của từng bước (`details`).
- Gắn lớp chẩn đoán thống nhất vào `removeEpsilon`, `removeUnit`, `removeUseless`, `replaceTerminals`, `binarize` và `validateCNF` theo kiến trúc **adapter không xâm lấn** (không phá vỡ chữ ký hay kết quả hiện tại của các module T04–T11).
- Đảm bảo và **chứng minh tự động bằng snapshot / `copy.deepcopy`** rằng không có hàm nào trong chuỗi chuyển đổi làm biến đổi trực tiếp đối tượng `Grammar` đầu vào, đồng thời cô lập hoàn toàn bản snapshot trong log khỏi các thao tác sửa đổi trên `output_grammar` sau khi chạy.
- Kiểm thử đủ các kịch bản: văn phạm hợp lệ, văn phạm lỗi (cả lỗi cú pháp văn bản lẫn lỗi cấu trúc `Grammar`), bước không thay đổi (`unchanged`) và toàn bộ pipeline nối tiếp sang `buildCNFIndex` (T11).

### 2.2. Phạm vi

- **Trong phạm vi T12:** Cài đặt [diagnostics.py](../../app/algorithms/cnf/diagnostics.py), re-export trong [`__init__.py`](../../app/algorithms/cnf/__init__.py), viết 46 test tự động trong [test_cnf_diagnostics.py](../../tests/test_cnf_diagnostics.py) và biên soạn tài liệu này.
- **Ngoài phạm vi T12:** Không sửa đổi logic thuật toán gốc của T02–T11 và không sửa `app/routes.py` (giữ ranh giới sạch với T10 và phần tích hợp cuối T21A).

---

## 3. Thiết kế cấu trúc Log & Diagnostics thống nhất

### 3.1. Vì sao cần lớp chuẩn hóa ở T12?

Trước T12, các module T04–T09 trả về cấu trúc log chưa đồng nhất giữa các thành viên:
- `EpsilonStepLog` (T04) chưa có snapshot `grammar_before`/`grammar_after`.
- `UnitStepLog` (T06) dùng tên trường `initial_production_count`/`final_production_count`, tách `original_unit_rules` và `added_productions` (chưa có danh sách `RuleChange` kèm nguyên nhân `reason` thống nhất và chưa có trường `warnings`).
- `UselessStepLog` (T07) chỉ có `removed_rules` (kèm `phase`), không có `added_rules`.
- `TerminalStepLog` và `BinarizeStepLog` (T08) chưa có trường `warnings`.
- `ValidateCNFResult` (T09) chỉ kiểm tra dạng chuẩn và trả `violations` / `summary`.

Module `diagnostics.py` chuẩn hóa toàn bộ 6 bước về chung một lược đồ JSON duy nhất:

| Lớp | Trường chính | Vai trò |
|---|---|---|
| `DiagnosticRuleChange` (`frozen=True`) | `action` (`added`/`removed`), `lhs`, `rhs`, `reason`, `to_dict()` (gồm chuỗi `rule`) | Mô tả rõ luật nào vừa được thêm hoặc xóa và nguyên nhân cụ thể ở mọi bước (kể cả tự sinh `reason` cho `removeUnit`). |
| `CNFStepDiagnostic` | `step`, `title`, `status` (`changed`/`unchanged`/`passed`/`failed`), `changed`, `input_grammar`, `output_grammar`, `rule_count_before`, `rule_count_after`, `rule_delta`, `added_rules`, `removed_rules`, `warnings`, `violations`, `summary`, `details` | Log chuẩn cho 1 bước; snapshot `input_grammar`/`output_grammar` được sao chép độc lập qua `.to_dict()`. |
| `CNFPipelineTrace` | `success`, `is_cnf`, `input_grammar`, `output_grammar`, `total_rules_before`, `total_rules_after`, `total_added_rules`, `total_removed_rules`, `steps`, `warnings`, `errors`, `validation` | Tổng hợp toàn bộ pipeline CFG → CNF, sẵn sàng xuất JSON cho API/UI. |

### 3.2. Danh sách API công khai

- **6 wrapper từng bước:** `trace_remove_epsilon`, `trace_remove_unit`, `trace_remove_useless`, `trace_replace_terminals`, `trace_binarize`, `trace_validate_cnf`.
- **2 hàm chạy toàn pipeline:**
  - `run_cnf_pipeline_with_trace(grammar)` (alias `traceCNFPipeline`): kiểm tra đầu vào `Grammar` (`TypeError` nếu sai kiểu), kiểm tra tiền điều kiện CFG (`_check_cfg_preconditions`: `start_symbol` hợp lệ và $V \cap \Sigma = \emptyset$), chạy lần lượt 5 bước biến đổi + `validateCNF`. Nếu bước biến đổi phát sinh `ValueError` hoặc kiểm chứng cuối thất bại, hàm ghi `status="failed"` và trả đầy đủ `errors` + log các bước trước đó thay vì crash.
  - `convert_cfg_text_to_cnf_with_trace(text, start_symbol=None)`: gọi `parseGrammar` trước; nếu lỗi cú pháp trả ngay `CNFPipelineTrace(success=False, is_cnf=False, steps=[], errors=[...])` kèm đủ số dòng/cột và gợi ý sửa từ T03.

### 3.3. Đảm bảo bất biến đầu vào (*Immutability*) và tính xác định (*Determinism*)

- Trước khi gọi hàm lõi của từng bước, wrapper chụp snapshot `grammar.to_dict()` và `grammar.production_count()`.
- Mọi hàm lõi T04–T09 và T11 đều tạo `Grammar` mới thay vì sửa trực tiếp `grammar` đầu vào.
- Trong `to_dict()` của `CNFStepDiagnostic` và `CNFPipelineTrace`, các cấu trúc lồng nhau (`input_grammar`, `output_grammar`, `details`, `violations`, `errors`) đều được sao chép sâu (`copy.deepcopy`), đảm bảo bên gọi sửa dữ liệu trả về không làm biến dạng log gốc.
- Toàn bộ `added_rules`, `removed_rules` được sắp theo `(lhs, rhs, action, reason)` nên chạy lặp nhiều lần luôn cho ra JSON giống nhau tuyệt đối.

---

## 4. Ví dụ Log JSON thực tế

### 4.1. Văn phạm hợp lệ đi qua đủ 6 bước

Đầu vào:
```text
S -> a A b | B | ε
A -> a
B -> C
C -> c
```

Trích xuất kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()` tại thời điểm merge PR #21 *(rút gọn `input_grammar`/`output_grammar`/`details` trong mỗi bước để dễ đọc; sau bản cập nhật chuẩn Hopcroft ở `remove_epsilon.py`, ví dụ này không cần sinh `S0` vì `S` không xuất hiện ở vế phải nên bước `remove_epsilon` giữ nguyên `S -> ε` với `status = "unchanged"`)*:

```json
{
  "success": true,
  "is_cnf": true,
  "total_rules_before": 6,
  "total_rules_after": 7,
  "total_added_rules": 11,
  "total_removed_rules": 10,
  "steps": [
    {
      "step": "remove_epsilon",
      "status": "changed",
      "rule_count_before": 6,
      "rule_count_after": 7,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "S0", "rhs": [], "rule": "S0 -> ε", "reason": "Giữ lại S0 -> ε để bảo toàn chuỗi rỗng ε ∈ L(G)."},
        {"action": "added", "lhs": "S0", "rhs": ["S"], "rule": "S0 -> S", "reason": "Thêm luật cho ký hiệu bắt đầu mới: Ký hiệu bắt đầu S có thể sinh chuỗi rỗng ε."}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S", "rhs": [], "rule": "S -> ε", "reason": "Loại bỏ luật sinh ε: S -> ε"}
      ],
      "warnings": [],
      "summary": "Loại bỏ 1 luật ε, thêm 2 luật thay thế (số luật: 6 -> 7)."
    },
    {
      "step": "remove_unit",
      "status": "changed",
      "rule_count_before": 7,
      "rule_count_after": 8,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "B", "rhs": ["c"], "rule": "B -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(B) = {B, C}."},
        {"action": "added", "lhs": "S", "rhs": ["c"], "rule": "S -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S) = {B, C, S}."},
        {"action": "added", "lhs": "S0", "rhs": ["a", "A", "b"], "rule": "S0 -> a A b", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S0) = {B, C, S, S0}."},
        {"action": "added", "lhs": "S0", "rhs": ["c"], "rule": "S0 -> c", "reason": "Kế thừa luật không đơn vị từ bao đóng đơn vị UNIT(S0) = {B, C, S, S0}."}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "B", "rhs": ["C"], "rule": "B -> C", "reason": "Loại bỏ luật đơn vị B -> C sau khi thay bằng các luật không đơn vị từ unit-closure."},
        {"action": "removed", "lhs": "S", "rhs": ["B"], "rule": "S -> B", "reason": "Loại bỏ luật đơn vị S -> B sau khi thay bằng các luật không đơn vị từ unit-closure."},
        {"action": "removed", "lhs": "S0", "rhs": ["S"], "rule": "S0 -> S", "reason": "Loại bỏ luật đơn vị S0 -> S sau khi thay bằng các luật không đơn vị từ unit-closure."}
      ],
      "warnings": [],
      "summary": "Loại bỏ 3 luật đơn vị, bổ sung 4 luật kế thừa (số luật: 7 -> 8)."
    },
    {
      "step": "remove_useless",
      "status": "changed",
      "rule_count_before": 8,
      "rule_count_after": 4,
      "rule_delta": -4,
      "added_rules": [],
      "removed_rules": [
        {"action": "removed", "lhs": "B", "rhs": ["c"], "rule": "B -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "C", "rhs": ["c"], "rule": "C -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "S", "rhs": ["a", "A", "b"], "rule": "S -> a A b", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."},
        {"action": "removed", "lhs": "S", "rhs": ["c"], "rule": "S -> c", "reason": "[unreachable] Luật sinh chứa ký hiệu không thể tiếp cận từ ký hiệu bắt đầu."}
      ],
      "warnings": [],
      "summary": "Loại bỏ 3 biến, 0 terminal và 4 luật vô ích (số luật: 8 -> 4)."
    },
    {
      "step": "replace_terminals",
      "status": "changed",
      "rule_count_before": 4,
      "rule_count_after": 6,
      "rule_delta": 2,
      "added_rules": [
        {"action": "added", "lhs": "S0", "rhs": ["T_A", "A", "T_B"], "rule": "S0 -> T_A A T_B", "reason": "Thay thế từ luật gốc S0 -> a A b"},
        {"action": "added", "lhs": "T_A", "rhs": ["a"], "rule": "T_A -> a", "reason": "Tạo biến trung gian T_A cho terminal 'a'"},
        {"action": "added", "lhs": "T_B", "rhs": ["b"], "rule": "T_B -> b", "reason": "Tạo biến trung gian T_B cho terminal 'b'"}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S0", "rhs": ["a", "A", "b"], "rule": "S0 -> a A b", "reason": "Thay thế terminal trong luật dài"}
      ],
      "warnings": [],
      "summary": "Tạo 2 biến trung gian thay terminal, đổi 1 luật dài (số luật: 4 -> 6)."
    },
    {
      "step": "binarize",
      "status": "changed",
      "rule_count_before": 6,
      "rule_count_after": 7,
      "rule_delta": 1,
      "added_rules": [
        {"action": "added", "lhs": "B1", "rhs": ["A", "T_B"], "rule": "B1 -> A T_B", "reason": "Tách nhị phân từ S0 -> T_A A T_B"},
        {"action": "added", "lhs": "S0", "rhs": ["T_A", "B1"], "rule": "S0 -> T_A B1", "reason": "Tách nhị phân từ S0 -> T_A A T_B"}
      ],
      "removed_rules": [
        {"action": "removed", "lhs": "S0", "rhs": ["T_A", "A", "T_B"], "rule": "S0 -> T_A A T_B", "reason": "Luật có độ dài 3 > 2 cần nhị phân hóa"}
      ],
      "warnings": [],
      "summary": "Tách 1 luật dài bằng 1 biến trung gian (số luật: 6 -> 7)."
    },
    {
      "step": "validate_cnf",
      "status": "passed",
      "rule_count_before": 7,
      "rule_count_after": 7,
      "rule_delta": 0,
      "added_rules": [],
      "removed_rules": [],
      "warnings": [],
      "summary": "Văn phạm đạt dạng chuẩn Chomsky (CNF) với 7 luật sinh hợp lệ."
    }
  ],
  "warnings": [],
  "errors": []
}
```

### 4.2. Văn phạm lỗi cú pháp

Đầu vào `"S -> A B\nA b"` cho kết quả thực tế từ `convert_cfg_text_to_cnf_with_trace(...).to_dict()`:

```json
{
  "success": false,
  "is_cnf": false,
  "input_grammar": null,
  "output_grammar": null,
  "total_rules_before": 0,
  "total_rules_after": 0,
  "total_added_rules": 0,
  "total_removed_rules": 0,
  "steps": [],
  "warnings": [],
  "errors": [
    {"line": 1, "column": 6, "code": "UNDEFINED_VARIABLE", "content": "S -> A B", "message": "Biến A chưa được khai báo.", "suggestion": "Bổ sung luật sinh cho biến A.", "stage": "parse_grammar"},
    {"line": 1, "column": 8, "code": "UNDEFINED_VARIABLE", "content": "S -> A B", "message": "Biến B chưa được khai báo.", "suggestion": "Bổ sung luật sinh cho biến B.", "stage": "parse_grammar"},
    {"line": 2, "column": 1, "code": "MISSING_ARROW", "content": "A b", "message": "Mỗi dòng phải có đúng một mũi tên.", "suggestion": "Sử dụng dạng S -> a | b.", "stage": "parse_grammar"}
  ],
  "validation": null
}
```

---

## 5. Kiểm thử và kết quả thực tế

### 5.1. Môi trường thực thi

- Hệ điều hành: Windows
- Python: `3.11` (theo môi trường chuẩn của repository / CI; kết quả có thể khác nhẹ về thời gian giữa các máy)
- Pytest: `9.2.0`

### 5.2. Lệnh chạy kiểm thử

```powershell
# Chạy riêng bộ test T12
.venv\Scripts\python.exe -m pytest tests/test_cnf_diagnostics.py -v

# Chạy toàn bộ bộ test dự án
.venv\Scripts\python.exe -m pytest -v
```

### 5.3. Bảng tổng hợp kết quả toàn dự án

| File kiểm thử | Task | Số test | PASS | FAIL | Thời gian |
|---|---|---:|---:|---:|---:|
| `tests/test_app.py` | T01 (TV1) | 4 | 4 | 0 | — |
| `tests/test_parser.py` | T02 (TV5) | 46 | 46 | 0 | — |
| `tests/test_parser_errors.py` | T03 (TV5) | 60 | 60 | 0 | — |
| `tests/test_remove_epsilon.py` | T04 (TV2) | 52 | 52 | 0 | — |
| `tests/test_parser_epsilon.py` | T05 (TV2) | 80 | 80 | 0 | — |
| `tests/test_cnf_unit.py` | T06 (TV3) | 20 | 20 | 0 | — |
| `tests/test_remove_useless.py` | T07 (TV5) | 70 | 70 | 0 | — |
| `tests/test_cnf_binarize.py` | T08 (TV3) | 21 | 21 | 0 | — |
| `tests/test_validate_cnf.py` | T09 (TV2) | 53 | 53 | 0 | — |
| `tests/test_tokenizer_cnf_sync.py` | Fix đồng bộ (PR #15, TV2) | 36 | 36 | 0 | — |
| `tests/test_input_ui.py` | T10 (TV3) | 15 | 15 | 0 | — |
| `tests/test_cnf_rule_index.py` | T11 (TV1) | 20 | 20 | 0 | — |
| **`tests/test_cnf_diagnostics.py`** | **T12 (TV2)** | **46** | **46** | **0** | **0.58s** |
| **Tổng toàn dự án (`python -m pytest -v`)** | **T01–T12** | **523** | **523** | **0** | **1.25s** |

> *Ghi chú:* Thời gian chạy trong bảng chỉ mang tính tham khảo. Thời gian chạy phụ thuộc cấu hình máy và môi trường Python.

### 5.4. Ca biên phát hiện và khắc phục trong quá trình kiểm thử T12

Ở lần chạy test đầu tiên, ca `test_overlapping_symbol_sets_fails_validation_in_pipeline` phát hiện rằng với `Grammar` dựng thủ công có $V \cap \Sigma \neq \emptyset$ (`variables={"S", "X"}`, `terminals={"X"}`, `S -> X`), bước `removeUnit` hiểu nhầm `S -> X` là luật đơn vị nên xóa đi, rồi `removeUseless` xóa luôn biến `X`, dẫn tới `validateCNF` ở cuối trả `is_cnf = True` và nuốt mất lỗi đầu vào. Sau khi bổ sung hàm kiểm tra tiền điều kiện `_check_cfg_preconditions` ở đầu `run_cnf_pipeline_with_trace` (kiểm tra $V \cap \Sigma = \emptyset$ và `start_symbol` hợp lệ trước khi biến đổi), pipeline chặn lỗi ngay từ đầu, trả `success = False`, `is_cnf = False` và ghi rõ `OVERLAPPING_SYMBOL_SETS` / `INVALID_START_SYMBOL` trong `errors`.

### 5.5. Ma trận kiểm thử T12 (`tests/test_cnf_diagnostics.py` - 46 test)

| Nhóm kiểm thử | Số test | Kịch bản kiểm chứng | Expected | Actual | Trạng thái |
|---|---:|---|---|---|---|
| `TestInputImmutabilitySnapshots` | 16 | Chụp `copy.deepcopy` + `to_dict()` trước/sau cho 7 hàm lõi (`addFreshStart`, `removeEpsilon`, `removeUnit`, `removeUseless`, `replaceTerminals`, `binarize`, `validateCNF`), `buildCNFIndex` (T11), 6 hàm `trace_*`, toàn pipeline; kiểm tra sửa `output_grammar` không ảnh hưởng input và snapshot trong log | Input bất biến 100%, `output is not input`, snapshot log cô lập | 16/16 khớp | **PASS** |
| `TestStepDiagnostics` | 7 | Kiểm tra chi tiết từng wrapper (`remove_epsilon`, `remove_unit` có chu trình và biến hết luật, `remove_useless` cả 2 pha, `replace_terminals`, `binarize`, `validate_cnf` cả `passed` & `failed`) | Đủ `input_grammar`, `output_grammar`, số luật, `reason`, `warnings`, `details` | 7/7 khớp | **PASS** |
| `TestUnchangedSteps` | 6 | Văn phạm đã đúng CNF qua cả pipeline và qua từng hàm `trace_*` đơn lẻ | `status="unchanged"`, `changed=False`, `rule_delta=0`, không có luật thêm/xóa | 6/6 khớp | **PASS** |
| `TestErrorAndEdgeCaseDiagnostics` | 11 | Text lỗi cú pháp nhiều dòng, text rỗng, input sai kiểu (`None`/`123`/`str`/`dict`), `V ∩ Σ ≠ ∅`, `start_symbol ∉ V`, bắt `ValueError` giữa bước, chu trình ngôn ngữ rỗng, ngôn ngữ chỉ có `ε` | Báo đúng `errors`/`warnings`, `TypeError` cho input sai kiểu, không crash | 11/11 khớp | **PASS** |
| `TestFullPipelineTraceAndContract` | 6 | 4 văn phạm đa dạng (biểu thức số học `+ * ( ) id num`, ngoặc cân bằng, tổng quát, đệ quy chéo) kiểm tra nối `steps[i].output_grammar == steps[i+1].input_grammar`, nối sang `buildCNFIndex`, tiêu đề sạch mã nội bộ, determinism 3 lần, `json.dumps` và alias `traceCNFPipeline` | Đủ 6 bước khớp nhau, `is_cnf=True`, JSON ổn định | 6/6 khớp | **PASS** |

---

## 6. Hạn chế và hướng tích hợp

1. **Chi phí bộ nhớ lưu snapshot ở mỗi bước:** Mỗi `CNFStepDiagnostic` giữ đầy đủ cả `input_grammar` và `output_grammar` dạng `dict` để đảm bảo tính độc lập khi hiển thị/kiểm tra từng bước. Với văn phạm có nhiều biến nullable liên tiếp gây bùng nổ $O(2^k)$ luật, dung lượng JSON trace tăng theo $O(\text{steps} \times |P|_{\max})$. Có thể tối ưu sau bằng cờ tùy chọn chỉ lưu `output_grammar` (vì `steps[i].input_grammar == steps[i-1].output_grammar`).
2. **Chưa đo thời gian chạy từng bước trong trace:** Module tập trung vào chẩn đoán logic và bất biến dữ liệu (để output JSON luôn xác định tuyệt đối khi chạy test lặp lại). Việc đo thời gian thực thi từng bước và tổng số luật trên bộ test lớn thuộc **T23 (Thực nghiệm)**.
3. **Chưa thay thế `_run_cnf_pipeline` trong `app/routes.py`:** Để giữ phạm vi sạch và tránh xung đột với cấu trúc response tự luận của T10 (TV3), `diagnostics.py` được thiết kế độc lập. Ở bước tích hợp cuối (**T21A**), backend có thể gọi trực tiếp `run_cnf_pipeline_with_trace` để loại bỏ trùng lặp logic gom log trong `routes.py`.
4. **Kiểm tra cấu trúc thủ công ở từng wrapper riêng lẻ:** Khi gọi trực tiếp từng hàm biến đổi đơn lẻ trên `Grammar` dựng tay có ký hiệu chưa khai báo (không đi qua `parseGrammar`), chỉ `replaceTerminals`/`binarize` ném `ValueError`; hàm tổng `run_cnf_pipeline_with_trace` đã bổ sung `_check_cfg_preconditions` cho `start_symbol` và $V \cap \Sigma = \emptyset$ cùng nhánh bắt `ValueError` an toàn.

---

## 7. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. Cách thiết kế lớp adapter chuẩn hóa 5 kiểu log khác nhau (`EpsilonStepLog`, `UnitStepLog`, `UselessStepLog`, `TerminalStepLog`/`BinarizeStepLog`, `ValidateCNFResult`) thành một lược đồ JSON duy nhất `CNFStepDiagnostic` mà không phải sửa code của các thành viên khác.
2. Cách xây dựng bộ test snapshot / `copy.deepcopy` kiểm chứng bất biến đầu vào cho toàn bộ các hàm từ T04 đến T12, và phân biệt giữa "không sửa input" với "cô lập tham chiếu snapshot khi sửa output".
3. Vì sao cần `_check_cfg_preconditions` ở đầu `run_cnf_pipeline_with_trace` (dẫn chứng cụ thể ca $V \cap \Sigma \neq \emptyset$ mà nếu không chặn sớm sẽ bị `removeUnit` + `removeUseless` xóa sạch thành `is_cnf = True`).
4. Phân biệt xử lý lỗi của `convert_cfg_text_to_cnf_with_trace` (lỗi cú pháp từ `parseGrammar`), `run_cnf_pipeline_with_trace` (lỗi kiểu `TypeError` vs lỗi cấu trúc `errors`), và trường hợp bước `unchanged`.
5. Hạn chế về bộ nhớ snapshot $O(\text{steps} \times |P|_{\max})$ và lý do không gắn timestamp/thời gian vào JSON trace để bảo toàn tính xác định (*determinism*).

---

## 8. Minh chứng

- [ ] Ảnh chụp terminal chạy riêng bộ test T12 (`pytest tests/test_cnf_diagnostics.py -v` - **46 passed**): `evidence/T12/t12-task-tests-passed.png`.
- [ ] Ảnh chụp terminal chạy toàn dự án (`pytest -v` - **523 passed**): `evidence/T12/t12-all-tests-passed.png`.
- [ ] Ảnh xác nhận GitHub Actions (`CI / test` và `CI / docker-build`) xanh: `evidence/T12/t12-ci-green.png`.
- [ ] Link Pull Request nhánh `feature/T12-cnf-diagnostics` vào `develop`.

---

## 9. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages - Chomsky Normal Form).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Chương 7: Properties of Context-Free Languages).
3. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. https://docs.pytest.org/ (truy cập ngày 10/12/2026).
4. Python Software Foundation (2025). *Python 3.11 Documentation — `copy` & `dataclasses`*. https://docs.python.org/3.11/ (truy cập ngày 10/12/2026).
5. Tài liệu nội bộ của nhóm: `T04-remove-epsilon.md` (TV2), `T06-remove-unit.md` (TV3), `T07-remove-useless.md` (TV5), `T08-terminal-binarization.md` (TV3), `T09-cnf-validator.md` (TV2), `T11-cnf-rule-index.md` (TV1).

---

## 10. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ đối chiếu cấu trúc log của các module T04–T09, thiết kế lớp chuẩn hóa `CNFStepDiagnostic`/`CNFPipelineTrace`, viết khung code `diagnostics.py`, bộ test snapshot bất biến `test_cnf_diagnostics.py` và biên tập tài liệu Markdown.
- **Phần tự kiểm chứng:** Đã trực tiếp rà soát phạm vi thiết kế, xử lý lỗi biên $V \cap \Sigma \neq \emptyset$ phát hiện trong lúc chạy test, chạy thực tế `pytest` xác nhận **46/46 test T12** và **523/523 test toàn dự án** đều PASS, kiểm tra mẫu JSON thực tế và nắm vững mã nguồn để bảo vệ.


<a id="source-13"></a>

## Nguồn 13 - T13 - TV1

- Tài liệu gốc: [T13-cyk-init.md](../contributions/TV1/T13-cyk-init.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T13-cyk-init.md).
- Nhánh chính: `feature/T13-cyk-init`.
- PR liên quan: [#25](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/25).
- Số dòng nguồn: 131.

# T13 - Khởi tạo bảng CYK và cấu trúc trace

## 1. Thông tin task

- Mã task: T13
- Thành viên: TV1
- Nhánh: `feature/T13-cyk-init`
- Đầu ra: bảng DP tam giác, hàng cơ sở và trace model cho CYK

## 2. Nội dung thực hiện

T13 tạo nền tảng để T14 cài đặt ba vòng lặp `length/start/split` của thuật
toán CYK. Phần này chưa kết luận Accepted/Rejected và chưa điền các hàng có
độ dài từ 2 trở lên.

### Cấu trúc bảng

Bảng được truy cập bằng `cell(start, length)`. Nội bộ,
`rows[length - 1][start]` chứa tập các biến sinh được đoạn token bắt đầu tại
`start` và có độ dài `length`.

Với 5 token, bảng có số ô theo từng hàng là `5, 4, 3, 2, 1`. Hàng đầu tiên
là hàng cơ sở, các hàng còn lại được để rỗng cho T14.

Minh họa tọa độ cho chuỗi `baaba` (`?` là ô T14 chưa điền):

| length | Các ô theo `start` |
| --- | --- |
| 5 | `(0,5) ?` |
| 4 | `(0,4) ?` · `(1,4) ?` |
| 3 | `(0,3) ?` · `(1,3) ?` · `(2,3) ?` |
| 2 | `(0,2) ?` · `(1,2) ?` · `(2,2) ?` · `(3,2) ?` |
| 1 | `(0,1) {B}` · `(1,1) {A,C}` · `(2,1) {A,C}` · `(3,1) {B}` · `(4,1) {A,C}` |

Khởi tạo bảng cần `O(n)` ô cơ sở và `O(n)` lần tra chỉ mục terminal (trung
bình `O(1)` mỗi lần). Việc cấp phát toàn bộ bảng tam giác cần `O(n²)` ô rỗng.

### Khởi tạo hàng cơ sở

Hàm `initialize_cyk(grammar, tokens)` tái sử dụng `build_cnf_index()` của T11:

1. Xác thực grammar đạt CNF và tạo `terminal_index`.
2. Tạo bảng tam giác rỗng.
3. Với mỗi token ở vị trí `i`, tra `terminal_index[token]`.
4. Thêm toàn bộ biến tìm được vào `cell(i, 1)`.
5. Tạo trace riêng cho từng biến.

Ví dụ với `A -> a`, `C -> a`, token `a` tạo ô `{A, C}` thay vì chỉ giữ một
biến.

### Trace model

Mỗi `CYKTraceEntry` lưu:

- biến và vế phải của luật;
- vị trí bắt đầu và độ dài đoạn;
- nguồn `terminal` hoặc `binary`;
- token của hàng cơ sở;
- `split`, biến trái và biến phải dành sẵn cho T14.

Quy ước chính thức: `split` là **độ dài đoạn con trái**, thỏa
`1 <= split < length`. Với ô `(start, length)`, hai ô con là
`(start, split)` và `(start + split, length - split)`. Đây không phải chỉ số
cắt tuyệt đối.

Trace được đánh chỉ mục bởi `(start, length, variable)` và giá trị là danh
sách entry để không làm mất nhiều cách sinh trong văn phạm mơ hồ.

## 3. Trường hợp biên

- Chuỗi rỗng tạo bảng kích thước 0 và trace rỗng.
- Chuỗi độ dài 1 tạo đúng một ô cơ sở.
- Terminal nhiều ký tự như `id` vẫn được xem là một token.
- Terminal không có producer giữ ô rỗng và được ghi theo từng lần gặp vào
  `unknown_tokens`, ví dụ `("x", "x")`. `tokens_not_in_grammar` phân biệt
  token ngoài Σ; `tokens_without_producer` là token thuộc Σ nhưng không có
  luật `A -> terminal`.
- Grammar chưa đạt CNF bị từ chối với mã vi phạm từ T09/T11.
- Grammar và danh sách token đầu vào không bị thay đổi.
- Kết quả có `to_dict()` ổn định và tương thích JSON.

Tầng gọi/API cần dùng
`tokenize_word(word, terminals=grammar.terminals)` trong
`app/services/tokenizer.py` trước khi gọi `initialize_cyk`. Hàm tiện ích
`run_cyk_word` của T14 thực hiện đúng luồng này.

## 4. API bàn giao cho T14

```python
result = initialize_cyk(grammar, tokens)
result.table.cell(start, length)
result.rule_index.variables_for_pair(left, right)
result.traces_for(start, length, variable)
```

T14 có thể thêm trực tiếp biến vào `table.cell(start, length)` và thêm
`CYKTraceEntry(source="binary", split=..., left_variable=...,
right_variable=...)` vào trace tương ứng.

## 5. Kiểm thử

Bộ test `tests/test_cyk_initialization.py` bao phủ:

- hình dạng bảng tam giác và hàng cơ sở;
- nhiều biến cùng sinh một terminal;
- trace, token lặp và terminal nhiều ký tự;
- chuỗi rỗng, terminal lạ và grammar sai CNF;
- tính bất biến, tính xác định và tuần tự hóa JSON;
- dữ liệu đầu vào sai kiểu và tọa độ ô ngoài phạm vi.

Kết quả kiểm tra tại thời điểm hoàn thành code:

- Test riêng T13: **23 passed**.
- Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.

## 6. Minh chứng

- [x] Test riêng T13 chạy thành công.
- [x] Toàn bộ test dự án chạy thành công.
- [x] [Pull request #25 đã merge](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/25).
- [x] GitHub Actions của PR #25 đã chạy xanh.

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T13/`.

### Test riêng T13

![23 test T13 đã chạy thành công](../contributions/TV1/evidence/T13/01-t13-tests-passed.png)

### Toàn bộ test dự án

![816 test của dự án đã chạy thành công](../contributions/TV1/evidence/T13/02-all-tests-passed.png)


<a id="source-14"></a>

## Nguồn 14 - T14 - TV1

- Tài liệu gốc: [T14-cyk-core.md](../contributions/TV1/T14-cyk-core.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T14-cyk-core.md).
- Nhánh chính: `feature/T14-cyk-core`.
- PR liên quan: [#26](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/26).
- Số dòng nguồn: 102.

# T14 - Thuật toán CYK hoàn chỉnh

## 1. Thông tin task

- Mã task: T14
- Thành viên: TV1
- Nhánh: `feature/T14-cyk-core`
- Đầu ra: `runCYK` hoàn chỉnh, bảng DP và trace/backpointer
- Task tiền nhiệm: T11 (rule index), T13 (bảng và hàng cơ sở)

## 2. Thuật toán

Sau khi T13 điền hàng cơ sở, T14 duyệt ba vòng:

```text
for length = 2..n:
    for start = 0..n-length:
        for split = 1..length-1:
            left  = cell(start, split)
            right = cell(start + split, length - split)
            for B in left, C in right:
                for A in pairIndex[(B, C)]:
                    add A vào cell(start, length)
                    lưu backpointer A -> B C
```

Quy ước `split` là **độ dài đoạn con trái**, không phải tọa độ tuyệt đối.
Vì vậy luôn có `1 <= split < length`.

Kết luận:

- Chuỗi khác rỗng được chấp nhận khi start symbol thuộc `cell(0, n)`.
- Chuỗi rỗng được chấp nhận khi grammar CNF có luật `S -> ε` hợp lệ.
- Các trường hợp còn lại trả về `Rejected`.

## 3. Trace và văn phạm mơ hồ

Mỗi binary trace lưu biến, cặp biến vế phải, `start`, `length`, `split` và
hai biến con. Một khóa `(start, length, variable)` giữ danh sách backpointer
nên không làm mất nhiều cách sinh của văn phạm mơ hồ. Khi xuất JSON, entry
được sắp xếp để kết quả xác định 100%.

## 4. Tokenizer và token không có producer

`run_cyk_word(grammar, word)` gọi:

```python
tokenize_word(word, terminals=grammar.terminals)
```

nhằm hỗ trợ terminal nhiều ký tự như `id`, `num` và toán tử. Kết quả phân
biệt `unknown_tokens`, `tokens_not_in_grammar` và
`tokens_without_producer` để T17 giải thích Rejected chính xác.

## 5. Độ phức tạp

Có `O(n²)` ô và `O(n³)` bộ `(length, start, split)`. Nhờ `pairIndex`, tra
một cặp `(B, C)` có chi phí trung bình `O(1)`. Nếu `m` là số biến tối đa
trong một ô và `k` là số producer tối đa của một cặp, thời gian là
`O(n³ · m² · k)`. Bộ nhớ bảng là `O(n² · |V|)` trong trường hợp xấu nhất,
cộng thêm bộ nhớ trace/backpointer.

## 6. Trường hợp kiểm thử

- Accepted và Rejected với grammar CYK kinh điển.
- Chuỗi rỗng, độ dài 1, terminal lạ và terminal đã khai báo nhưng thiếu luật.
- Văn phạm mơ hồ với nhiều split/backpointer.
- `start > 0` để chứng minh split là độ dài tương đối.
- Terminal nhiều ký tự qua tokenizer dùng chung.
- Grammar chưa CNF và grammar sai kiểu.
- Chuỗi dài, tính bất biến và JSON xác định.
- Luồng tích hợp `CFG -> CNF -> CYK` với chuỗi đúng và sai.

## 7. File thay đổi

- `app/algorithms/cyk/core.py`
- `app/algorithms/cyk/initialization.py`
- `app/algorithms/cyk/__init__.py`
- `tests/test_cyk_core.py`
- `docs/contributions/TV1/T13-cyk-init.md`
- `docs/contributions/TV1/T14-cyk-core.md`

## 8. Minh chứng

- [x] Test riêng T14: **27 passed**.
- [x] Toàn bộ dự án tại lần kiểm chứng lại: **816 passed**.
- [ ] Pull request đã merge.
- [ ] GitHub Actions xanh.

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T14/`.

### Test riêng T14

![27 test T14 chạy thành công](../contributions/TV1/evidence/T14/01-t14-tests-passed.png)

### Toàn bộ test dự án

![816 test của dự án chạy thành công](../contributions/TV1/evidence/T14/02-all-tests-passed.png)

### Bảng CYK thực tế cho chuỗi baaba

![Bảng CYK và kết quả Accepted của baaba](../contributions/TV1/evidence/T14/03-cyk-baaba-table.png)


<a id="source-15"></a>

## Nguồn 15 - T15 - TV1

- Tài liệu gốc: [T15-test-cnf.md](../contributions/TV1/T15-test-cnf.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T15-test-cnf.md).
- Nhánh chính: `feature/T15-test-cnf`.
- PR liên quan: [#27](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/27), [#28](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/28).
- Số dòng nguồn: 132.

# T15 - Báo cáo kiểm thử tích hợp CFG → CNF

## 1. Thông tin task

- Mã task: T15
- Thành viên: TV1
- Nhánh: `feature/T15-test-cnf`
- Đầu ra: bộ test tích hợp và báo cáo chất lượng pipeline CNF
- File test chính: `tests/test_cnf_pipeline_integration.py`

## 2. Phạm vi kiểm thử

Bộ test chạy liên tục các bước:

1. `removeEpsilon`
2. `removeUnit`
3. `removeUseless`
4. `replaceTerminals`
5. `binarize`
6. `validateCNF`

Sau từng bước, test kiểm tra đúng hậu điều kiện: chỉ start symbol được phép
sinh ε, không còn unit production, không còn ký hiệu vô ích, terminal trong
luật dài đã được thay bằng biến, luật dài đã được nhị phân hóa và kết quả
cuối đạt CNF.

## 3. Trường hợp được bao phủ

- Grammar chuẩn và grammar đã ở CNF.
- Chu trình unit/nullable.
- Ngôn ngữ rỗng.
- Luật trùng.
- Luật trùng được tạo ra giữa các bước khi nhiều unit rule cùng kéo một luật terminal lên.
- Loại đồng thời biến và terminal không reachable.
- Tránh ghi đè khi tên `S0` đã tồn tại và cần tạo start symbol mới.
- Nhiều lỗi CNF cùng lúc.
- Trùng tên biến trung gian `T_A`, `T_A_1`, `B1`, `B2`.
- Grammar có tập biến và terminal giao nhau.
- Tính xác định của báo cáo pipeline.
- Grammar đầu vào không bị thay đổi sau từng hàm chuyển đổi.
- Luồng tích hợp CFG → CNF → CYK.

## 4. Idempotence và bảo toàn ngôn ngữ

Pipeline được chạy lần hai trên output CNF của lần đầu. Test yêu cầu:

- lần hai vẫn `success=True` và `is_cnf=True`;
- không có error;
- output tiếp tục vượt qua `validateCNF`;
- kết quả membership của CYK giống nhau trên tập chuỗi đại diện và toàn bộ
  chuỗi `a/b` có độ dài từ 0 đến 6.

Tên start symbol hoặc biến trung gian có thể được chuẩn hóa lại giữa hai lần,
vì vậy idempotence được đánh giá theo tính hợp lệ và ngôn ngữ, không buộc tên
biến phụ phải giống tuyệt đối.

## 5. Kết quả tự động

- Test riêng T15: **28 passed / 0 failed — Pass rate 100%**.
- Toàn bộ dự án tại lần kiểm chứng lại: **816 passed / 0 failed — Pass rate 100%**.
- Không phát hiện hồi quy trong các task T01–T14.
- `git diff --check`: không có lỗi whitespace.

### Lỗi và khoảng trống

- Không phát hiện lỗi sản phẩm mới trong phạm vi kiểm thử tự động.
- Test hữu hạn không thay thế chứng minh hình thức bảo toàn ngôn ngữ cho mọi
  CFG và mọi độ dài chuỗi.
- Chưa thực hiện benchmark hiệu năng với grammar cực lớn.

## 6. Đối chiếu JFLAP

CFG dùng để đối chiếu:

```text
S → a S b | a b
```

File mở trực tiếp bằng JFLAP:
`docs/contributions/TV1/evidence/T15/jflap/t15-source.jff`.

Kết quả của chương trình (theo chuẩn Hopcroft, không cần tạo `S0` vì văn phạm không sinh `ε`):

```text
Start: S
S   → T_A B1 | T_A T_B
B1  → S T_B
T_A → a
T_B → b
```

Kết quả chuyển sang CNF trên **JFLAP 7.1** (`Convert → Transform Grammar → Do All`):

```text
Start: S
S    → B(a) D(1) | B(a) B(b)
D(1) → S B(b)
B(a) → a
B(b) → b
```

So sánh giữa chương trình và JFLAP 7.1:

- **Điểm giống nhau:** Cùng ký hiệu bắt đầu `S` (không tạo `S0`), cùng **4 biến**, cùng **5 luật sinh** dạng chuẩn `A → BC` hoặc `A → a`, cùng hướng tách nhị phân hóa `S → (a)(S b)`, tương ứng đẳng cấu 1–1 (`S ↔ S`, `T_A ↔ B(a)`, `T_B ↔ B(b)`, `B1 ↔ D(1)`) và bảo toàn ngôn ngữ $\{a^n b^n \mid n \ge 1\}$.
- **Điểm khác nhau:** Chỉ khác quy ước đặt tên biến trung gian (`T_A`, `T_B`, `B1` so với `B(a)`, `B(b)`, `D(1)` của JFLAP).

## 7. Minh chứng

- [x] Test riêng T15 chạy thành công (`28 passed`).
- [x] Toàn bộ test dự án chạy thành công (`816 passed`).
- [x] Đối chiếu trực tiếp bằng JFLAP 7.1.
- [x] Pull request đã merge (PR #27, PR #28).
- [x] GitHub Actions xanh (PR #27, PR #28).

Ảnh minh chứng được lưu tại `docs/contributions/TV1/evidence/T15/`.

### Test riêng T15

![Minh chứng test tích hợp CNF chạy thành công](../contributions/TV1/evidence/T15/01-t15-tests-passed.png)

### Toàn bộ test dự án

![Minh chứng toàn bộ test dự án chạy thành công](../contributions/TV1/evidence/T15/02-all-tests-passed.png)

### Output pipeline thực tế

![Pipeline CFG sang CNF thành công](../contributions/TV1/evidence/T15/03-cnf-pipeline-output.png)

### Đối chiếu CNF bằng JFLAP 7.1

![Kết quả chuyển sang CNF trên JFLAP 7.1](../contributions/TV1/evidence/T15/04-jflap-cnf.png)



<a id="source-16"></a>

## Nguồn 16 - T16 - TV2

- Tài liệu gốc: [T16-test-cyk.md](../contributions/TV2/T16-test-cyk.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV2/T16-test-cyk.md).
- Nhánh chính: `feature/T16-test-cyk`.
- PR liên quan: [#30](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30), [#31](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/31).
- Số dòng nguồn: 347.

# T16 — Kiểm thử CYK, So sánh Membership CFG vs CNF & Tổng hợp Độ phức tạp (R13, R20)

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T16 |
| Người thực hiện | Phạm Đăng Khôi — TV2 |
| Nhóm công việc | Kiểm thử (`Kiểm thử & đánh giá`) |
| Nhánh GitHub | `feature/T16-test-cyk` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Mục báo cáo liên quan | **R20** (*Thiết kế bộ test CYK*), **R13** (*Độ phức tạp và giới hạn CYK*, tổng hợp từ T14 & T16) |
| Đầu ra | `tests/test_cyk.py`, `scripts/benchmark_cyk.py`, báo cáo code coverage (`pytest-cov`), file đối chiếu JFLAP `evidence/T16/jflap/t16-cyk-classic.jff`, báo cáo `T16-test-cyk.md` |

---

## 2. Mục tiêu và phạm vi

### 2.1. Mục tiêu

- Xây dựng bộ kiểm thử tự động toàn diện `tests/test_cyk.py` cho thuật toán CYK (`T11`, `T13`, `T14`), bao phủ đầy đủ các trường hợp:
  - Chuỗi `Accepted` và `Rejected` trên văn phạm CNF chuẩn.
  - Chuỗi rỗng `""` / `"ε"` (cả khi $\varepsilon \in L(G)$ lẫn $\varepsilon \notin L(G)$).
  - Chuỗi độ dài `1` (cả `Accepted` với terminal đơn / terminal nhiều ký tự `id` lẫn `Rejected`).
  - Terminal lạ ngoài bảng chữ cái $\Sigma$, terminal thuộc $\Sigma$ nhưng không có luật sinh, và trường hợp trộn lẫn lặp nhiều vị trí.
  - Văn phạm mơ hồ có nhiều điểm chia `split` và nhiều luật khác nhau tại cùng một điểm chia.
  - Chuỗi dài (`n = 20..25`) và các văn phạm ngôn ngữ rỗng ($L(G) = \emptyset$) hoặc chỉ sinh $\varepsilon$ ($L(G) = \{\varepsilon\}$).
  - Kiểm chứng toàn bộ nội dung bảng DP, cấu trúc trace/backpointer và khả năng tái dựng lại đúng chuỗi đầu vào.
- So sánh tự động kết quả `Accepted / Rejected` trên **cùng tập chuỗi giữa CFG gốc và CNF sau chuyển đổi** bằng một bộ nhận diện độc lập (**Earley oracle**), bảo đảm tính tương đương ngôn ngữ $L(G_{\text{CFG}}) = L(G_{\text{CNF}})$.
- Đối chiếu kết quả CYK trực tiếp bằng **JFLAP 7.1** cho một tập chuỗi đại diện (Accepted và Rejected).
- Tổng hợp phân tích **độ phức tạp lý thuyết, số liệu thực nghiệm và giới hạn của thuật toán CYK** phục vụ trực tiếp mục báo cáo cuối kỳ **R13** (kết hợp phân tích từ T14 và thực nghiệm đo trên T16).

### 2.2. Phạm vi

- **Trong phạm vi T16:** Thiết kế và triển khai `tests/test_cyk.py`, chuẩn bị file mẫu JFLAP `t16-cyk-classic.jff`, chạy kiểm thử hồi quy toàn dự án, đo thời gian thực thi thực tế phục vụ R13 và lập báo cáo `T16-test-cyk.md`.
- **Ngoài phạm vi T16:** Không chỉnh sửa mã nguồn sản phẩm trong `app/` (vì kiểm thử tự động xác nhận `app/algorithms/cyk/` không có lỗi đúng đắn). Dựng cây dẫn xuất trực quan (T18), giao diện bảng CYK (T19/T20) và benchmark quy mô lớn toàn hệ thống (T23) thuộc phạm vi các task tiếp theo.

---

## 3. Phương pháp kiểm thử và Cách xác định kết quả đúng (*Test Oracle*)

Để bảo đảm tính khách quan và không rơi vào kiểm thử vòng tròn (lấy kết quả của chính CYK làm đáp án), `tests/test_cyk.py` dùng **4 cơ chế Test Oracle độc lập**:

1. **Bộ nhận diện Earley độc lập trên CFG gốc (`earley_accepts`):**
   - Cài đặt thuật toán Earley [3] kèm bước tính tập biến `nullable` và cơ chế tiến dấu chấm qua biến nullable (Aycock–Horspool), chạy trực tiếp trên **CFG tổng quát chưa chuyển CNF** (hỗ trợ đồng thời $\varepsilon$-production, đệ quy trái $E \to E + T \mid T$, chu trình đơn vị $A \to B \to A$, ký hiệu vô ích và terminal nhiều ký tự `id`/`num`/toán tử).
   - Hoàn toàn độc lập với pipeline `CFG → CNF` (T04–T09) và `run_cyk` (T11–T14).
2. **Kiểm tra toàn bộ bất biến bảng DP và backpointer (`_assert_cyk_invariants`):**
   - Khẳng định bảng có đúng $\frac{n(n+1)}{2}$ ô; với mọi ô không rỗng `table.cell(start, length)` và mọi biến `var` trong ô đó, phải tồn tại ít nhất một `CYKTraceEntry`.
   - Với trace `"terminal"`: kiểm tra `length == 1`, `token == tokens[start]`, luật `(token,) ∈ P[var]`, `split is None`.
   - Với trace `"binary"`: kiểm tra `1 <= split < length`, luật `(left_var, right_var) ∈ P[var]`, `left_var ∈ cell(start, split)`, `right_var ∈ cell(start + split, length - split)`.
3. **Đệ quy tái dựng chuỗi từ backpointer (`_reconstruct_yield`):**
   - Với mọi chuỗi `Accepted` độ dài $n \ge 1$, lần ngược đệ quy từ `(0, n, start_symbol)` theo các `CYKTraceEntry` về lá và kiểm tra dãy terminal thu được khớp chính xác `result.table.tokens`.
4. **Đếm tổng số cây dẫn xuất theo số Catalan (`_count_parse_trees`):**
   - Với văn phạm mơ hồ chuẩn $S \to S S \mid a$, tổng số cây dẫn xuất khác nhau đọc ra từ đồ thị trace tại `(0, n, "S")` phải bằng đúng số Catalan $C_{n-1} = \frac{1}{n}\binom{2n-2}{n-1}$ (`1, 1, 2, 5, 14, 42` ứng với $n = 1..6$).

---

## 4. Ma trận kiểm thử CYK (phục vụ R20)

File `tests/test_cyk.py` gồm **7 lớp kiểm thử** với tổng cộng **73 ca kiểm thử tự động** (`73/73 PASS` trong `0.47s`).

### 4.1. Tổng quan 7 nhóm kiểm thử trong `tests/test_cyk.py`

| Nhóm kiểm thử (Class) | Phân loại | Số test | Nội dung bao phủ chính | Kết quả |
|---|---|---:|---|---|
| `TestCYKBasicMembership` | Hợp lệ / Biên / Lỗi token | 17 | Accepted/Rejected văn phạm kinh điển (11 chuỗi), độ dài 1 (Accepted & Rejected), chuỗi rỗng `""`/`"ε"`, terminal lạ ngoài $\Sigma$ và thuộc $\Sigma$ không có producer | **17/17 PASS** |
| `TestCYKDPTableAndTrace` | Cấu trúc DP & Trace | 3 | So khớp chính xác 15/15 ô bảng DP cho `baaba`, kiểm tra mọi trace ở `(0, 5, "S")` và ô nội bộ `(1, 4)` có `start > 0`, xác minh chuỗi bị từ chối vẫn điền đúng các đoạn con hợp lệ | **3/3 PASS** |
| `TestCYKAmbiguityAndMultipleDerivations` | Mơ hồ & Đa dẫn xuất | 8 | $S \to S S \mid a$ với $n = 1..6$ khớp số split `n - 1` và số cây Catalan $C_{n-1}$, 2 luật khác nhau cùng 1 điểm chia (`S -> AB \| CD`), biểu thức số học mơ hồ `E -> E+E \| E*E \| id` sau CNF | **8/8 PASS** |
| `TestCYKLongStringsAndEmptyLanguages` | Chuỗi dài & Biên ngôn ngữ | 6 | Chuỗi dài $a^{12}b^{12}$ ($n=24$), ngoặc cân bằng ($n=20$), biểu thức số học (`21` token), chuỗi mơ hồ ($n=25$), ngôn ngữ rỗng ($L=\emptyset$) và ngôn ngữ chỉ sinh $\varepsilon$ ($L=\{\varepsilon\}$) | **6/6 PASS** |
| `TestCFGvsCNFMembershipEquivalence` | So sánh CFG gốc vs CNF | 12 | Kiểm chứng Earley oracle; đối chiếu 8 văn phạm CFG đa dạng (75 cặp chuỗi có chọn lọc) và vét cạn 381 phép kiểm tra độ dài `0..6` trên $\{a,b\}$ | **12/12 PASS** |
| `TestCYKContractsAndDeterminism` | Hợp đồng API & Bất biến | 21 | Nhận `tuple` & alias `runCYK`, từ chối 8 dạng `tokens` sai kiểu/rỗng, từ chối 4 dạng `word` không phải `str`, từ chối đủ 6 lỗi phi CNF lớn, bất biến đầu vào, determinism 3 lần & JSON, đồng nhất với `initialize_cyk` | **21/21 PASS** |
| `TestCYKComplexitySanity` | Kiểm chứng hình học & End-to-end | 6 | Tổng số ô bảng luôn đúng $\frac{n(n+1)}{2}$ với $n \in \{0, 1, 5, 10, 20\}$; kiểm chứng vòng tròn `convert_cfg_text → run_cyk_word` | **6/6 PASS** |
| **Tổng cộng (`tests/test_cyk.py`)** | **Toàn bộ R20** | **73** | **Phủ đủ các nhóm kịch bản yêu cầu (code coverage đo riêng ở Mục 7.2)** | **73/73 PASS** |

### 4.2. Chi tiết các hạng mục kiểm thử trọng tâm (Expected / Actual / Pass–Fail)

| Mã TC | Phân loại | Kịch bản & Input tóm tắt | Kết quả mong đợi (Expected) | Kết quả thực tế (Actual) | Trạng thái |
|---|---|---|---|---|---|
| `TC-CYK01` | Hợp lệ | Văn phạm kinh điển (`S→AB\|BC`, `A→BA\|a`, `B→CC\|b`, `C→AB\|a`) với 4 chuỗi thuộc ngôn ngữ (`baaba`, `bab`, `ab`, `ba`) và 7 chuỗi ngoài ngôn ngữ (`""`, `a`, `b`, `aba`, `aab`, `baabb`, `bbbbb`) | 4 chuỗi `Accepted` (tái dựng được chuỗi gốc từ backpointer), 7 chuỗi `Rejected`, thỏa bất biến DP/trace | 11/11 ca khớp chính xác | **PASS** |
| `TC-CYK02` | Biên (độ dài 1) | `S -> a \| A B`, `A -> a`, `B -> b` với `["a"]` & `["b"]`; và `S -> id` với `"id"` | `["a"]` → `Accepted` (`cell(0,1)={"S","A"}`, tái dựng `("a",)`); `["b"]` → `Rejected` (`cell(0,1)={"B"}`); `"id"` → `Accepted` (`tokens=("id",)`) | Khớp hoàn toàn cả Accepted và Rejected | **PASS** |
| `TC-CYK03` | Biên (chuỗi rỗng) | Chuỗi `""`, `"   "`, `"ε"`, `"  ε  "` trên 2 CNF: có `S0 -> ε` và không có `ε` | Có `S0 -> ε` → `Accepted`, bảng kích thước `0`; không có `ε` → `Rejected`, bảng kích thước `0` | 4/4 dạng chuỗi rỗng khớp chính xác | **PASS** |
| `TC-CYK04` | Lỗi token | CNF `S -> A A \| a`, `A -> a`, `Σ={a, z}` (`z` thuộc `Σ` nhưng thiếu producer; `x` ngoài `Σ`) chạy trên `["a", "z", "x", "z"]` | `Accepted=False`, `unknown_tokens=("z", "x", "z")`, `tokens_not_in_grammar=("x",)`, `tokens_without_producer=("z", "z")`, `cell(0,1)={"S","A"}`, các ô vị trí `1,2,3` rỗng | Phân loại đúng cả 3 trường và 4 ô cơ sở | **PASS** |
| `TC-CYK05` | Bảng DP & Trace | Chuỗi `baaba` trên văn phạm kinh điển | Khớp đủ 15/15 ô của 5 hàng DP; `(0,5,"S")` có đủ 2 trace (`split=1: S→BC` và `split=2: S→AB`); `(1,4)` có `S` với `split ∈ {1,3}`, `A` với `{2,3}`, `C` với `{1}` | Khớp toàn bộ bảng và mọi tọa độ `split` tương đối | **PASS** |
| `TC-CYK06` | Mơ hồ (Catalan) | `S -> S S \| a` với $w = a^n$, $n \in \{1..6\}$ | Ô đỉnh có đúng `n - 1` điểm chia; tổng cây dẫn xuất đọc từ trace bằng $C_{n-1} \in \{1, 1, 2, 5, 14, 42\}$ | 6/6 độ dài khớp chính xác số Catalan | **PASS** |
| `TC-CYK07` | Mơ hồ cùng split | `S -> A B \| C D`, `A -> a`, `C -> a`, `B -> b`, `D -> b` với `["a", "b"]` | `traces_for(0, 2, "S")` lưu đủ 2 entry cùng `split=1` với `rule_rhs` là `("A","B")` và `("C","D")` | Bảo toàn đủ cả 2 luật tại cùng `split=1` | **PASS** |
| `TC-CYK08` | Chuỗi dài | $a^{12}b^{12}$ ($n=24$), ngoặc cân bằng ($n=20$), biểu thức số học (`21` token), chuỗi mơ hồ $a^{25}$ ($n=25$) kèm biến thể sai | Chuỗi hợp lệ `Accepted` và tái dựng đúng dãy token; biến thể sai `Rejected` | 4/4 nhóm chuỗi dài khớp hoàn toàn | **PASS** |
| `TC-CYK09` | Biên ngôn ngữ | `Grammar()` rỗng, CNF `productions={}`, CNF chỉ có `S -> S S`, và CNF `L={ε}` | 3 văn phạm ngôn ngữ rỗng trả `Rejected` với mọi chuỗi (kể cả `""`); `L={ε}` chỉ `Accepted` với `""` | Khớp hoàn toàn | **PASS** |
| `TC-CYK10` | Hợp đồng & Bất biến | 8 dạng `tokens` sai, 4 dạng `word` sai, 6 lỗi phi CNF (`UNIT_PRODUCTION`, `EPSILON_NOT_START`, `TERMINAL_IN_BINARY`, `LONG_RHS`, `OVERLAPPING_SYMBOL_SETS`, `START_ON_RHS_WITH_EPSILON`), bất biến & determinism 3 lần | Đúng ngoại lệ `TypeError`/`ValueError` kèm mã vi phạm; input không bị mutate; `json.dumps(to_dict())` trùng khớp 3/3 lần | 21/21 ca PASS | **PASS** |

---

## 5. Báo cáo so sánh Membership giữa CFG gốc và CNF sau chuyển đổi

Để kiểm chứng rằng toàn bộ pipeline `CFG → CNF` (T04 → T06 → T07 → T08 → T09) bảo toàn chính xác ngôn ngữ khi chạy CYK, T16 chạy so sánh trực tiếp giữa **Earley trên CFG gốc** và **CYK trên CNF sau chuyển đổi** trên **8 văn phạm CFG đa dạng** (bao gồm cả 3 trường hợp start symbol theo chuẩn Hopcroft, đệ quy trái, toán tử, terminal nhiều ký tự, chu trình đơn vị và ngôn ngữ rỗng):

| Mã VP | Văn phạm CFG gốc | Đặc trưng kiểm thử | Trước CNF (`\|V\|`, `\|P\|`) | Sau CNF (`\|V\|`, `\|P\|`, Start) | Số chuỗi thử (Acc / Rej) | Tỷ lệ khớp CFG vs CNF | Thời gian chạy |
|---|---|---|---:|---|---:|---:|---:|
| `G1` | `S -> a S b \| a b` | $a^n b^n\ (n \ge 1)$, TH1 Hopcroft (không tạo `S0`) | `1`, `2` | `4`, `5`, `S` | 11 (4 / 7) | **11/11 (100%)** | `0.90 ms` |
| `G2` | `S -> a S b \| ε` | $a^n b^n\ (n \ge 0)$, TH3 Hopcroft (tạo `S0 -> S \| ε`) | `1`, `2` | `6`, `9`, `S0` | 10 (4 / 6) | **10/10 (100%)** | `0.66 ms` |
| `G3` | `S -> a A b \| B \| ε; A -> a A \| a; B -> C; C -> c; U -> z` | Tổng hợp `ε` + unit + useless, TH2 Hopcroft (giữ `S -> ε`) | `5`, `8` | `5`, `8`, `S` | 11 (5 / 6) | **11/11 (100%)** | `1.05 ms` |
| `G4` | `E -> E + T \| T; T -> T * F \| F; F -> ( E ) \| id \| num` | Đệ quy trái, toán tử `+ * ( )`, terminal nhiều ký tự `id`/`num` | `3`, `7` | `13`, `22`, `E` | 12 (6 / 6) | **12/12 (100%)** | `1.55 ms` |
| `G5` | `S -> ( S ) \| S S \| ε` | Ngôn ngữ ngoặc cân bằng Dyck mơ hồ + `S0` | `1`, `3` | `6`, `11`, `S0` | 11 (6 / 5) | **11/11 (100%)** | `1.08 ms` |
| `G6` | `S -> a S a \| b S b \| a \| b \| ε` | Palindrome trên $\{a, b\}$ + `S0` | `1`, `5` | `8`, `19`, `S0` | 12 (9 / 3) | **12/12 (100%)** | `1.35 ms` |
| `G7` | `S -> A; A -> B \| a; B -> A \| ε` | Chu trình unit $A \leftrightarrow B$ kết hợp nullable gián tiếp | `3`, `5` | `1`, `2`, `S` | 4 (2 / 2) | **4/4 (100%)** | `0.20 ms` |
| `G8` | `S -> A; A -> B; B -> A` | Chu trình vô ích không sinh chuỗi ($L(G) = \emptyset$) | `3`, `3` | `1`, `0`, `S` | 4 (0 / 4) | **4/4 (100%)** | `0.07 ms` |
| **Tổng** | **8 văn phạm đa dạng** | **Đủ mọi bước của pipeline CNF + CYK** | — | — | **75 (36 / 39)** | **75/75 (100%)** | **6.86 ms** |

Ngoài 75 cặp có chọn lọc, `test_exhaustive_binary_strings_length_0_to_6_match_cfg_cnf_and_math` kiểm tra **vét cạn toàn bộ $2^0 + 2^1 + \dots + 2^6 = 127$ chuỗi nhị phân độ dài $0..6$** trên 3 văn phạm (`G1`, `G2`, `G6` — tổng cộng **381 phép so sánh 3 chiều** giữa hàm đặc trưng toán học, Earley trên CFG gốc và CYK trên CNF): **khớp 381/381 (100%)**, không xuất hiện bất kỳ sai lệch nào.

---

## 6. Tổng hợp độ phức tạp và giới hạn thuật toán CYK (phục vụ R13)

Mục này tổng hợp phân tích cấu trúc thuật toán từ **T14** (`docs/contributions/TV1/T14-cyk-core.md`, `app/algorithms/cyk/core.py`) cùng số liệu đo thực nghiệm trực tiếp trong **T16**.

### 6.1. Độ phức tạp thời gian: Lý thuyết vs Cài đặt thực tế

Với chuỗi đầu vào $w$ độ dài $n = |w|$ và văn phạm CNF $G = (V, \Sigma, P, S)$:

1. **Bước tiền xử lý lập chỉ mục (`build_cnf_index` — T11) và khởi tạo hàng cơ sở (`initialize_cyk` — T13):**
   - Duyệt toàn bộ tập luật để xây `terminal_index` và `pair_index` tốn $O(|P|)$.
   - Khởi tạo bảng tam giác gồm $\frac{n(n+1)}{2}$ ô và điền hàng cơ sở độ dài $1$ tốn $O(n^2 + n \cdot |V|)$.
2. **Vòng lặp quy hoạch động chính (`run_cyk` — T14):**
   - Số bộ ba `(length, start, split)` được duyệt là:
     $$\sum_{l=2}^{n} (n - l + 1)(l - 1) = \frac{(n - 1)n(n + 1)}{6} = \Theta(n^3)$$
   - **Theo phân tích sách giáo khoa [1], [2]:** nếu tại mỗi bộ ba duyệt toàn bộ các luật nhị phân trong $P$, thời gian là $O(n^3 \cdot |P|)$.
   - **Theo cài đặt lập chỉ mục `pairIndex` trong dự án (T11 + T14):** tại mỗi bộ ba `(length, start, split)`, thuật toán chỉ duyệt các cặp `(B, C) ∈ cell(start, split) × cell(start + split, length - split)` và tra cứu bảng băm `pair_index[(B, C)]` trong $O(1)$ trung bình. Đặt $m \le |V|$ là số biến tối đa trong một ô và $k \le |V|$ là số biến tối đa sinh cùng một cặp `(B, C)`, chi phí tra cứu và điền bảng là $O(n^3 \cdot m^2 \cdot k)$ (nhanh hơn rõ rệt khi bảng thưa, $m \ll |V|$). Trong trường hợp xấu nhất khi mọi ô chứa nhiều biến, cận trên vẫn bị chặn bởi $O(n^3 \cdot |P|)$ cho phần điền tập biến (vì mỗi luật $A \to BC \in P$ chỉ kích hoạt tối đa 1 lần cho mỗi bộ ba `(length, start, split)`).
3. **Chi phí phụ do bảo đảm tính xác định và ghi nhận `trace` trong `app/algorithms/cyk/core.py`:**
   - Gọi `sorted(left_cell)`, `sorted(right_cell)`, `sorted(producers)` (dòng 104, 105, 110) để bảo đảm thứ tự JSON ổn định.
   - Gọi `rule_index.variables_for_pair(...)` tạo bản sao `set(...)` ở mỗi cặp `(B, C)` (`rule_index.py:41`).
   - Dòng 126 `core.py` thực hiện `if entry not in entries:` (duyệt tuyến tính trên danh sách `entries` của ô `(start, length, variable)`). Với văn phạm không mơ hồ (`len(entries) <= 1`), chi phí là $O(1)$; nhưng với văn phạm mơ hồ dày (`S -> S S | a`), `len(entries)` tăng theo $O(l)$, làm vòng kiểm tra trùng trong mỗi ô tăng thành $O(l^2)$ và đẩy tổng thời gian vùng chuỗi dài lên $O(n^4)$ dù thực tế mỗi bộ `(split, left_variable, right_variable, variable)` vốn đã duy nhất.

### 6.2. Độ phức tạp bộ nhớ

- **Bảng DP tam giác:** Có đúng $\frac{n(n+1)}{2}$ ô, mỗi ô lưu tập con các biến $\subseteq V$, nên bộ nhớ bảng là $O(n^2 \cdot |V|)$.
- **Cấu trúc `trace/backpointer`:** Mỗi khóa `(start, length, variable)` lưu danh sách các cách chia hợp lệ (dạng *packed parse forest*). Trong trường hợp xấu nhất trên văn phạm mơ hồ dày, mỗi ô độ dài $l$ có tối đa $l - 1$ điểm chia và $|V|^2$ cặp biến con cho mỗi biến cha, nên tổng số `CYKTraceEntry` là $O(n^3 \cdot |V|^3)$. Điểm mạnh của cấu trúc này là nén toàn bộ số cây dẫn xuất tăng theo hàm mũ (số Catalan $C_{n-1} = \Theta(4^n / n^{3/2})$) vào dung lượng đa thức $O(n^3 \cdot |V|^3)$.

### 6.3. Ảnh hưởng của bước chuyển CFG → CNF lên kích thước văn phạm

Vì CYK tỷ lệ trực tiếp với kích thước văn phạm CNF (`|V|`, `|P|`), bước chuyển đổi CFG → CNF tác động mạnh lên hệ số hằng của CYK. Từ bảng số liệu đo thật ở Mục 5:
- Văn phạm đơn giản như `G1` tăng từ `(|V|=1, |P|=2)` lên `(|V|=4, |P|=5)` (`2.5×` số luật).
- Văn phạm biểu thức số học `G4` (chứa nhiều luật dài 3 ký tự và toán tử) tăng từ `(|V|=3, |P|=7)` lên `(|V|=13, |P|=22)` (`3.14×` số luật, `4.33×` số biến).
- Văn phạm palindrome `G6` tăng từ `(|V|=1, |P|=5)` lên `(|V|=8, |P|=19)` (`3.80×` số luật).
- Riêng trường hợp có $k$ biến nullable liên tiếp trong cùng một luật (như `S -> A B C D` ở T05), bước `removeEpsilon` có thể làm số luật tăng theo hàm mũ $O(2^k)$ trước khi đưa vào CYK.

### 6.4. Số liệu đo thời gian chạy thực tế theo độ dài `n` (tái lập bằng script)

Số liệu được đo trực tiếp bằng script [scripts/benchmark_cyk.py](../../scripts/benchmark_cyk.py) (môi trường Windows 11, Python `3.13.7` trong `.venv`, cấu hình `warmup=1`, `runs=5`, lấy trung vị `statistics.median`):

```powershell
.venv\Scripts\python.exe scripts/benchmark_cyk.py --warmup 1 --runs 5
```

| Văn phạm CNF thử nghiệm | Độ dài `n` | Số ô $\frac{n(n+1)}{2}$ | Số `CYKTraceEntry` | Thời gian trung vị (ms) | Tỷ lệ tăng khi gấp đôi `n` |
|---|---:|---:|---:|---:|---|
| **Không mơ hồ** `a^k b^k` CNF (`\|V\|=4, \|P\|=5`) | 6 | 21 | 11 | 0.080 | — |
| (`S -> a S b \| a b`, chuỗi $a^{n/2}b^{n/2}$) | 10 | 55 | 19 | 0.189 | — |
| | 16 | 136 | 31 | 0.544 | — |
| | 20 | 210 | 39 | 0.890 | `20 → 40`: **7.57×** (sát $2^3 = 8\times$) |
| | 24 | 300 | 47 | 1.537 | — |
| | 30 | 465 | 59 | 2.905 | — |
| | 40 | 820 | 79 | 6.736 | — |
| **Biểu thức số học** CNF (`\|V\|=13, \|P\|=22`) | 5 | 15 | 19 | 0.130 | — |
| (`id + num * id + ...`, độ dài `2k - 1`) | 11 | 66 | 49 | 0.340 | — |
| | 19 | 190 | 105 | 1.168 | `19 → 39`: **6.49×** (gần $2^3 = 8\times$) |
| | 29 | 435 | 199 | 3.064 | — |
| | 39 | 780 | 315 | 7.587 | — |
| **Mơ hồ dày** `S -> S S \| a` (`\|V\|=1, \|P\|=2`) | 5 | 15 | 25 | 0.100 | — |
| (chuỗi $a^n$) | 10 | 55 | 175 | 0.555 | `5 → 10`: **5.56×** |
| | 15 | 120 | 575 | 2.196 | — |
| | 20 | 210 | 1,350 | 5.775 | `10 → 20`: **10.41×** |
| | 25 | 325 | 2,625 | 14.548 | — |
| | 30 | 465 | 4,525 | 32.735 | — |
| | 40 | 820 | 10,700 | 70.979 | `20 → 40`: **12.29×** (ảnh hưởng `entry not in entries`) |

> *Nhận xét từ số liệu thực nghiệm:* Với hai văn phạm thực tế ít mơ hồ (`a^k b^k` và biểu thức số học), khi độ dài chuỗi tăng gấp đôi (`20 → 40` và `19 → 39`), thời gian chạy tăng khoảng `6.5–7.6×` (sát với lý thuyết $2^3 = 8\times$ của $O(n^3)$) và chỉ mất khoảng `6.7–7.6 ms` ở $n \approx 40$. Ngược lại, trên văn phạm mơ hồ cực đại `S -> S S | a`, tại `n = 40` tổng số trace lên tới `10,700` bản ghi và thời gian nhảy `12.29×` (vượt $8\times$) do phép kiểm tra trùng tuyến tính `if entry not in entries:` tại `core.py:126`. *(Thời gian tuyệt đối dao động nhẹ giữa các lần chạy theo tải CPU, nhưng tỷ lệ tăng trưởng và số lượng `cells` / `traces` là bất biến.)*

### 6.5. Giới hạn thực tế của CYK và hệ thống hiện tại

1. **Bắt buộc văn phạm đầu vào đạt chuẩn CNF:** CYK không chạy trực tiếp trên CFG tùy ý; mọi đầu vào đều phải đi qua 5 bước chuyển đổi CNF, làm tăng `|V|`, `|P|` và khiến cấu trúc cây dẫn xuất CNF khác với cây dẫn xuất CFG ban đầu.
2. **Hạn chế mở rộng theo độ dài chuỗi $n$:** Với độ phức tạp $O(n^3)$ về thời gian và $O(n^2 \cdot |V|)$ về bộ nhớ bảng DP, CYK rất phù hợp cho minh họa học thuật và chuỗi ngắn/vừa ($n \le 40\text{–}50$), nhưng không thích hợp để phân tích tệp mã nguồn hàng nghìn token như trình biên dịch thực tế (thường dùng LL/LR với độ phức tạp tuyến tính $O(n)$).
3. **Bùng nổ trace và cây dẫn xuất trên văn phạm mơ hồ:** Dù bảng DP vẫn gọn trong $O(n^2 |V|)$, số backpointer tăng theo $O(n^3)$ và số cây dẫn xuất tăng theo số Catalan $C_{n-1}$. Do đó các bước trực quan hóa sau (T18/T20) chỉ nên dựng 1 hoặc một số ít cây đại diện thay vì liệt kê toàn bộ cây.
4. **Ngoại lệ chuỗi rỗng $\varepsilon$:** Vòng lặp chính của CYK chỉ xử lý chuỗi độ dài $n \ge 1$; chuỗi rỗng được kiểm tra riêng qua luật `S -> ε` (hoặc `S0 -> ε`) ở bước kết luận.

---

## 7. Kết quả chạy kiểm thử tự động & Phân tích lỗi / khoảng trống

### 7.1. Lệnh chạy kiểm thử và kết quả toàn dự án

Chạy riêng bộ test T16 và toàn dự án trong môi trường ảo `.venv` (Windows, Python `3.13.7`, Pytest `9.2.0`):

```powershell
.venv\Scripts\python.exe -m pytest -v tests/test_cyk.py
.venv\Scripts\python.exe -m pytest -v tests/test_cyk_initialization.py tests/test_cyk_core.py tests/test_cyk.py
.venv\Scripts\python.exe -m pytest -q
```

| File kiểm thử | Task | Số test | PASS | FAIL |
|---|---|---:|---:|---:|
| `tests/test_app.py` | T01 | 4 | 4 | 0 |
| `tests/test_parser.py` | T02 | 46 | 46 | 0 |
| `tests/test_parser_errors.py` | T03 | 60 | 60 | 0 |
| `tests/test_remove_epsilon.py` | T04 | 53 | 53 | 0 |
| `tests/test_parser_epsilon.py` | T05 | 80 | 80 | 0 |
| `tests/test_cnf_unit.py` | T06 | 20 | 20 | 0 |
| `tests/test_remove_useless.py` | T07 | 70 | 70 | 0 |
| `tests/test_cnf_binarize.py` | T08 | 21 | 21 | 0 |
| `tests/test_validate_cnf.py` | T09 | 53 | 53 | 0 |
| `tests/test_input_ui.py` | T10 | 17 | 17 | 0 |
| `tests/test_tokenizer_cnf_sync.py` | Fix sync | 36 | 36 | 0 |
| `tests/test_cnf_rule_index.py` | T11 | 24 | 24 | 0 |
| `tests/test_cnf_diagnostics.py` | T12 | 46 | 46 | 0 |
| `tests/test_cyk_initialization.py` | T13 | 23 | 23 | 0 |
| `tests/test_cyk_core.py` | T14 | 27 | 27 | 0 |
| `tests/test_cnf_pipeline_integration.py` | T15 | 28 | 28 | 0 |
| **`tests/test_cyk.py`** | **T16 (TV2)** | **73** | **73** | **0** |
| **Tổng toàn dự án** | **T01–T16** | **681** | **681** | **0** |

- Riêng `tests/test_cyk.py`: **73 passed / 0 failed** (`0.47s`).
- Nhóm test CYK (`T13 + T14 + T16`): **123 passed / 0 failed** (`0.69s`).
- Toàn bộ dự án (`pytest`): **681 passed / 0 failed** (`1.20s`), không phát hiện lỗi hồi quy ở bất kỳ task nào từ T01–T15.

### 7.2. Báo cáo độ phủ mã nguồn (Code Coverage — `pytest-cov`)

Đo trực tiếp trên gói `app/algorithms/cyk` bằng `pytest-cov==7.1.0` (`coverage==7.18.0`, đã bổ sung vào `requirements.txt`):

```powershell
# Coverage theo toàn bộ bộ test thuộc mô-đun CYK (T11 + T13 + T14 + T16 = 147 tests)
.venv\Scripts\python.exe -m pytest --cov=app.algorithms.cyk --cov-branch --cov-report=term-missing tests/test_cnf_rule_index.py tests/test_cyk_initialization.py tests/test_cyk_core.py tests/test_cyk.py

# Coverage khi chỉ chạy riêng file tests/test_cyk.py (73 tests)
.venv\Scripts\python.exe -m pytest --cov=app.algorithms.cyk --cov-branch --cov-report=term-missing tests/test_cyk.py
```

**Bảng 1 — Code coverage trên toàn nhóm test CYK (`T11 + T13 + T14 + T16`, 147 tests):**

| Module (`app/algorithms/cyk/`) | Statements | Miss | Branch | BrPart | Cover (%) | Missing |
|---|---:|---:|---:|---:|---:|---|
| `__init__.py` | 4 | 0 | 0 | 0 | **100%** | — |
| `core.py` | 55 | 0 | 20 | 1 | **99%** | `126->110` |
| `initialization.py` | 96 | 0 | 26 | 0 | **100%** | — |
| `rule_index.py` | 38 | 0 | 12 | 0 | **100%** | — |
| **Tổng (`app/algorithms/cyk`)** | **193** | **0** | **58** | **1** | **99%** | `core.py:126->110` |

- **Statement coverage:** **193 / 193 (100%)**, 0 dòng chưa chạy.
- **Line + Branch coverage:** **99%**, chỉ còn duy nhất 1 nhánh bán phần `core.py:126->110` (nhánh `False` của `if entry not in entries:`). Nhánh này không bao giờ xảy ra về mặt toán học vì các vòng lặp duyệt tập `set` nên mỗi bộ `(split, left_variable, right_variable, variable)` vốn đã duy nhất — kết quả coverage đồng thời xác nhận trực tiếp nhận xét hiệu năng ở Mục 6.1.

**Bảng 2 — Code coverage khi chỉ chạy riêng `tests/test_cyk.py` (73 tests):**

| Module (`app/algorithms/cyk/`) | Statements | Miss | Branch | BrPart | Cover (%) | Missing |
|---|---:|---:|---:|---:|---:|---|
| `__init__.py` | 4 | 0 | 0 | 0 | **100%** | — |
| `core.py` | 55 | 1 | 20 | 2 | **96%** | `126->110`, `149` |
| `initialization.py` | 96 | 4 | 26 | 4 | **93%** | `96`, `98`, `100`, `102` |
| `rule_index.py` | 38 | 4 | 12 | 1 | **90%** | `25`, `31`, `46`, `71` |
| **Tổng (`tests/test_cyk.py` độc lập)** | **193** | **9** | **58** | **7** | **94%** | — |

*(9 dòng không chạy khi đứng riêng là các kiểm tra lỗi biên tọa độ `CYKTable.cell()` dòng `96, 98, 100, 102` thuộc unit test T13, các alias/export `CNFRuleIndex` dòng `25, 31, 46, 71` thuộc unit test T11 và kiểm tra sai kiểu `Grammar` dòng `149` thuộc T14.)*

### 7.3. Lỗi phát hiện, khoảng trống coverage và lưu ý tích hợp

- **Lỗi mã nguồn sản phẩm (`app/algorithms/cyk/`):** Không phát hiện lỗi đúng đắn (correctness bug) nào trong T11, T13 và T14.
- **Lỗi kỳ vọng tự phát hiện trong quá trình viết test T16 (đã sửa triệt để):**
  1. Ở lần chạy đầu của `test_trace_entries_for_baaba_top_cell_and_nonzero_start`, kỳ vọng ban đầu nhầm rằng ô đỉnh `(0, 5, "S")` của `baaba` chỉ có 1 điểm chia (`split=1`) và `(1, 4, "C")` có `{1, 3}`. Đối chiếu lại bằng bảng DP cho thấy `(0, 5, "S")` thực sự có **2 cách sinh hợp lệ** (`split=1` qua `S -> BC` và `split=2` qua `S -> AB`), còn tại `(1, 4)` biến có `{1, 3}` là `S` (`S -> AB` ở `split=1` và `S -> BC` ở `split=3`), `A` có `{2, 3}` và `C` có `{1}`. Test đã được cập nhật kiểm tra đủ cả 2 trace ở ô đỉnh và cả 3 biến tại `(1, 4)`.
  2. Ở `test_long_arithmetic_expression_21_tokens`, chuỗi mẫu ban đầu mới có 19 token thay vì 21; đã bổ sung `+ num` ở cuối để khớp chính xác `table.size == 21`.
- **Khoảng trống coverage đã được lấp đầy bởi T16:**
  - Trong `tests/test_cyk_core.py` (T14), hàm `test_accepts_single_terminal_word` thực tế đang kiểm tra chuỗi độ dài 1 bị `Rejected` (`S -> a` với `["b"]`). T16 (`test_single_token_word_accepted_and_rejected`) bổ sung đầy đủ cả ca độ dài 1 `Accepted` (terminal đơn và terminal nhiều ký tự `id`) lẫn `Rejected`.
- **Lưu ý tối ưu hiệu năng cho T23 (thực nghiệm) và tích hợp T17/T18/T20:**
  - Nếu T23 benchmark chuỗi dài ($n \ge 50$) trên văn phạm mơ hồ, nên xem xét bỏ `if entry not in entries:` ở `core.py:126` (hoặc dùng tập kiểm tra $O(1)$) và tránh copy `set(...)` lặp ở `rule_index.py:41` để đưa thời gian về đúng $O(n^3)$.
  - T17 có thể khai thác trực tiếp `tokens_not_in_grammar` và `tokens_without_producer` đã được T16 kiểm chứng khi trộn lẫn trong cùng một chuỗi.
  - T18 khi dựng cây dẫn xuất cần xử lý trường hợp đa backpointer (nhiều `split` hoặc nhiều luật cùng `split`) bằng cách chọn nhánh xác định hoặc giới hạn số cây hiển thị.

---

## 8. Đối chiếu JFLAP cá nhân (TV2)

Văn phạm CNF kinh điển dùng để đối chiếu trực tiếp bằng **JFLAP 7.1** (lưu tại `docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff`):

```text
S → AB | BC
A → BA | a
B → CC | b
C → AB | a
```

Cách chạy đối chiếu trên JFLAP 7.1: mở file `t16-cyk-classic.jff` → chọn `Input → Multiple Brute Force Parse` → nhập 5 chuỗi bên dưới → nhấn `Run Inputs`:

| STT | Chuỗi kiểm tra | Kết quả chương trình (`run_cyk`) | Kết quả thực tế trên JFLAP 7.1 | Trạng thái đối chiếu |
|---:|---|---|---|---|
| 1 | `baaba` | **Accepted** (`S ∈ cell(0, 5)`, 2 nhánh ở ô đỉnh) | **Accept** (`140 nodes generated`) | **Khớp 100%** |
| 2 | `bab` | **Accepted** (`S ∈ cell(0, 3)`) | **Accept** | **Khớp 100%** |
| 3 | `aab` | **Rejected** (`cell(0, 3) = {B}`, không chứa `S`) | **Reject** | **Khớp 100%** |
| 4 | `baabb` | **Rejected** (`S ∉ cell(0, 5)`) | **Reject** | **Khớp 100%** |
| 5 | `b` | **Rejected** (`cell(0, 1) = {B}`, không chứa `S`) | **Reject** | **Khớp 100%** |

Kết quả đối chiếu trên **JFLAP 7.1** trùng khớp **5/5 chuỗi (100%)** với kết quả của `run_cyk`.

---

## 9. Nội dung chuẩn bị bảo vệ cá nhân (TV2)

1. **Cách chứng minh CFG gốc và CNF sau chuyển đổi có cùng ngôn ngữ trong kiểm thử tự động:** Giải thích cơ chế *Test Oracle* độc lập bằng thuật toán Earley (`earley_accepts`) chạy trực tiếp trên CFG thô (hỗ trợ cả `ε`, đệ quy trái, chu trình đơn vị) rồi đối chiếu với `run_cyk` trên CNF qua 8 văn phạm (75 cặp chọn lọc + 381 phép kiểm tra vét cạn độ dài `0..6`).
2. **Cách xác minh bảng DP và backpointer đúng mà không phụ thuộc cảm tính:** Trình bày 3 tầng kiểm chứng trong T16: (i) đối chiếu từng ô trong 15/15 ô của `baaba`, (ii) kiểm tra bất biến toàn bảng `_assert_cyk_invariants` kèm tái dựng chuỗi gốc `_reconstruct_yield`, và (iii) kiểm tra số lượng cây dẫn xuất văn phạm mơ hồ $S \to SS \mid a$ khớp chính xác số Catalan $C_{n-1}$.
3. **Giải thích độ phức tạp và giới hạn CYK (R13):** Phân biệt mô hình sách giáo khoa $O(n^3 |P|)$ và mô hình lập chỉ mục `pairIndex` $O(n^3 \cdot m^2 \cdot k)$, phân tích bộ nhớ bảng $O(n^2 |V|)$ vs `trace` $O(n^3 |V|^3)$, ảnh hưởng của việc phình luật sau CNF và dẫn chứng bảng đo thực tế từ `scripts/benchmark_cyk.py` (vì sao `a^k b^k` tăng `7.57×` còn `S -> SS | a` tăng `12.29×` khi `n` tăng từ `20 → 40`, và vì sao nhánh `core.py:126->110` là nhánh chết khi đo bằng `pytest-cov`).
4. **Giải thích quy ước `split` tương đối:** Minh họa bằng ô `(1, 4)` của chuỗi `baaba` (`start = 1 > 0`, `split = 1` chia thành `(1, 1)` và `(2, 3)`).

---

## 10. Minh chứng

- [x] Ảnh đối chiếu 5 chuỗi (`baaba`, `bab`, `aab`, `baabb`, `b`) trên JFLAP 7.1 (**5/5 khớp**):

  ![T16 JFLAP verification result](../contributions/TV2/evidence/T16/t16-jflap-result.png)

- [x] Ảnh chụp terminal chạy riêng bộ test T16 (`pytest -v tests/test_cyk.py` — **73 passed**):

  ![T16 task tests passed](../contributions/TV2/evidence/T16/t16-task-tests-passed.png)

- [x] Ảnh chụp terminal chạy toàn dự án (`pytest` — **681 passed**):

  ![T16 all tests passed](../contributions/TV2/evidence/T16/t16-all-tests-passed.png)

- [x] Ảnh chụp báo cáo code coverage thật bằng `pytest-cov` (**147 passed**, **100% statement / 99% line+branch** cho `app/algorithms/cyk`):

  ![T16 CYK code coverage](../contributions/TV2/evidence/T16/t16-coverage.png)

- [x] Xác nhận GitHub Actions xanh (`CI / test` và `CI / docker-build`, run #97 của PR #30): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30/checks
- [x] Link Pull Request nhánh `feature/T16-test-cyk` vào `develop` (đã duyệt & merge): https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/30

---

## 11. Tài liệu tham khảo

1. Sipser, M. (2012). *Introduction to the Theory of Computation* (3rd ed.). Cengage Learning. (Chương 2: Context-Free Languages; Chương 7: Time Complexity — CYK Algorithm).
2. Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2006). *Introduction to Automata Theory, Languages, and Computation* (3rd ed.). Pearson Education. (Mục 7.4.4: Testing Membership in a CFL — CYK Algorithm).
3. Earley, J. (1970). An Efficient Context-Free Parsing Algorithm. *Communications of the ACM*, 13(2), 94–102.
4. Rodger, S. H., & Finley, T. W. (2006). *JFLAP: An Interactive Formal Languages and Automata Package*. Jones & Bartlett Learning. (JFLAP 7.1 — Brute Force Parse).
5. Pytest Development Team (2025). *Pytest Documentation (v9.2)*. Truy cập tại https://docs.pytest.org/.
6. Tài liệu đóng góp nội bộ của nhóm: `docs/contributions/TV1/T11-cnf-rule-index.md`, `docs/contributions/TV1/T13-cyk-init.md`, `docs/contributions/TV1/T14-cyk-core.md`, `docs/contributions/TV1/T15-test-cnf.md`.

---

## 12. Khai báo sử dụng AI

- **Công cụ sử dụng:** Trợ lý AI hỗ trợ rà soát mã nguồn `app/algorithms/cyk/`, thiết kế bộ nhận diện Earley oracle và các hàm kiểm tra bất biến DP/trace trong `tests/test_cyk.py`, lập script đo thời gian chạy phục vụ R13 và biên tập báo cáo `T16-test-cyk.md`.
- **Phần tự kiểm chứng:** Toàn bộ 73 ca test T16, 123 ca test nhóm CYK và 681 ca test toàn dự án đã được chạy thực tế bằng Pytest trên máy cục bộ (0 failed); toàn bộ số liệu biến/luật và thời gian đo R13 được thu thập trực tiếp từ thực thi thật trên `.venv`; thành viên TV2 tự thực hiện đối chiếu JFLAP 7.1, nắm vững mã nguồn kiểm thử và chịu trách nhiệm giải thích khi bảo vệ.


<a id="source-17"></a>

## Nguồn 17 - T17 - TV3

- Tài liệu gốc: [T17-cyk-explanation.md](../contributions/TV3/T17-cyk-explanation.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV3/T17-cyk-explanation.md).
- Nhánh chính: `feature/T17-cyk-explanation`.
- PR liên quan: [#32](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/32), [#33](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/33).
- Số dòng nguồn: 168.

# T17 - Mô Hình Dữ Liệu Giải Thích CYK & Thống Kê Độ Phức Tạp

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T17 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Hạng mục | Thuật toán / API Contract |
| Hàm & Lớp chính | `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity`, `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason` |
| Nhánh GitHub | `feature/T17-cyk-explanation` |
| Repository | `cfg-cnf-cyk-visualizer` |
| Bàn giao cho | TV4 sử dụng trực tiếp ở **T19** (render giao diện giải thích & thống kê) |
| Phạm vi | Chỉ xây dựng explanation model, complexity stats và API contract JSON; **không render parse tree hoặc panel UI** |

---

## 2. Mục tiêu

1. Xây dựng mô hình dữ liệu giải thích CYK (`CYKExplanation`) từ ô đích $T[0, n]$, bảng quy hoạch động (`CYKTable`), tập backpointer (`CYKTraceEntry`) và các lỗi đầu vào (nếu có).
2. Với kết quả **Accepted**: trích xuất luật sinh và điểm chia chính (`primary_splits`: `split`, hai ô con trái/phải, chuỗi con tương ứng), số cách sinh tại ô đích và phát hiện **grammar mơ hồ (`is_ambiguous`)**.
3. Với kết quả **Rejected**: phân loại chính xác nguyên nhân không thể sinh tiếp (`EMPTY_STRING_NOT_ACCEPTED`, `UNKNOWN_TERMINAL`, `NO_TERMINAL_PRODUCER`, `EMPTY_BASE_CELL`, `NO_VALID_COMBINATION`, `START_SYMBOL_MISSING`, `INPUT_ERROR`).
4. Trả về đầy đủ thống kê độ phức tạp (`n`, `production_count`, `table_cells`, `non_empty_cells`, `split_evaluations`, `combination_checks`, `trace_entries_count`, `estimated_operations`, `theoretical_time`, `theoretical_space`) qua module contract và `POST /api/cyk`.

---

## 3. Thiết kế Module & API Contract (Bàn giao cho TV4 — T19)

### 3.1. Các file mã nguồn liên quan

- [`app/algorithms/cyk/explanation.py`](../../app/algorithms/cyk/explanation.py): Cài đặt `explain_cyk` (`explainCYK`), `explain_cyk_input_error`, `compute_cyk_complexity` và các dataclass `CYKExplanation`, `CYKComplexityStats`, `CYKKeySplit`, `CYKRejectionReason`.
- [`app/algorithms/cyk/__init__.py`](../../app/algorithms/cyk/__init__.py): Export toàn bộ hàm & dataclass của T17.
- [`app/routes.py`](../../app/routes.py): Nối `run_cyk` (T14) + `explain_cyk` (T17) vào `POST /api/cyk`, trả thêm các trường `cyk`, `explanation`, `complexity`, `accepted`, `membership`.
- [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py): 9 test cases kiểm thử chi tiết module và API contract.

### 3.2. Cấu trúc JSON trả về từ `POST /api/cyk` (Contract cho T19)

Khi hợp lệ (HTTP `200`):
```json
{
  "success": true,
  "cyk_implemented": true,
  "accepted": true,
  "membership": "Accepted",
  "cyk": { "...": "CYKResult.to_dict() từ T14" },
  "explanation": {
    "accepted": true,
    "membership": "Accepted",
    "start_symbol": "S",
    "tokens": ["b", "a", "a", "b", "a"],
    "top_cell_variables": ["A", "C", "S"],
    "is_ambiguous": true,
    "root_derivation_count": 2,
    "total_derivation_count": 2,
    "summary": "Chuỗi độ dài n = 5 được CHẤP NHẬN (Accepted)...",
    "primary_splits": [
      {
        "variable": "S",
        "rule": "S -> A B",
        "rule_rhs": ["A", "B"],
        "source": "binary",
        "start": 0,
        "length": 5,
        "split": 3,
        "left_cell": [0, 3],
        "right_cell": [3, 2],
        "left_variable": "A",
        "right_variable": "B",
        "left_substring": ["b", "a", "a"],
        "right_substring": ["b", "a"]
      }
    ],
    "rejection_reasons": [],
    "input_errors": [],
    "complexity": {
      "n": 5,
      "variable_count": 4,
      "terminal_count": 2,
      "production_count": 8,
      "table_cells": 15,
      "non_empty_cells": 14,
      "split_evaluations": 20,
      "combination_checks": 36,
      "trace_entries_count": 28,
      "estimated_operations": 1000,
      "theoretical_time": "O(n^3 * |P|)",
      "theoretical_space": "O(n^2 * |V|)"
    }
  },
  "complexity": { "...": "trùng với explanation.complexity" }
}
```

Khi có lỗi đầu vào (HTTP `400`):
- Trả `success: false`, `errors: [...]`, kèm `explanation` có `rejection_reasons[0].code == "INPUT_ERROR"` để T19 luôn xử lý thống nhất theo một schema duy nhất.

### 3.3. Bảng mã nguyên nhân Rejected (`CYKRejectionReason.code`)

| Mã lỗi (`code`) | Ý nghĩa |
|---|---|
| `INPUT_ERROR` | Văn phạm CFG có lỗi cú pháp hoặc chuỗi đầu vào rỗng không hợp lệ |
| `EMPTY_STRING_NOT_ACCEPTED` | Chuỗi đầu vào là `ε` ($n = 0$) nhưng văn phạm không có luật $S \to \varepsilon$ |
| `UNKNOWN_TERMINAL` | Chuỗi chứa token không thuộc bảng chữ cái $\Sigma$ của văn phạm |
| `NO_TERMINAL_PRODUCER` | Token thuộc $\Sigma$ nhưng không có luật sinh dạng $A \to a$ trong CNF |
| `EMPTY_BASE_CELL` | Hàng cơ sở (độ dài 1) có ít nhất một ô $T[i, 1] = \emptyset$ |
| `NO_VALID_COMBINATION` | Hàng cơ sở đầy đủ nhưng ô đích $T[0, n] = \emptyset$ do không có điểm chia $(B, C)$ khớp luật nhị phân |
| `START_SYMBOL_MISSING` | Ô đích $T[0, n]$ khác rỗng nhưng không chứa ký hiệu bắt đầu $S$ |

---

## 4. Công thức thống kê độ phức tạp

Với chuỗi đầu vào độ dài $n$ và văn phạm CNF $G = (V, \Sigma, P, S)$:
- **Số ô bảng tam giác (`table_cells`):** $\frac{n(n + 1)}{2}$ (bằng $0$ khi $n = 0$).
- **Tổng số điểm chia (`split_evaluations`):** $\sum_{\ell=2}^{n} (n - \ell + 1)(\ell - 1) = \frac{n(n^2 - 1)}{6}$.
- **Số phép kết hợp thực tế (`combination_checks`):**
  $$\sum_{\ell=2}^{n} \sum_{i=0}^{n-\ell} \sum_{k=1}^{\ell-1} |T[i, k]| \cdot |T[i+k, \ell-k]|$$
- **Ước lượng độ phức tạp lý thuyết:** Thời gian $O(n^3 \cdot |P|)$ (`estimated_operations` $= n^3 \cdot |P|$, bằng $0$ khi $n = 0$), bộ nhớ $O(n^2 \cdot |V|)$.

---

## 5. Kết quả kiểm thử tự động

Bộ kiểm thử được đặt tại [`tests/test_cyk_explanation.py`](../../tests/test_cyk_explanation.py):

| STT | Hàm kiểm thử | Nội dung kiểm tra | Kết quả |
|---|---|---|---|
| 1 | `test_explain_cyk_short_string_accepted_and_rejected` | Chuỗi ngắn $n=1$ (Accepted & Rejected thiếu start symbol) | PASSED |
| 2 | `test_explain_cyk_empty_string_accepted_and_rejected` | Chuỗi rỗng `ε` ($n=0$) có và không có $S \to \varepsilon$ | PASSED |
| 3 | `test_explain_cyk_classic_accepted_key_splits_and_complexity` | Chuỗi `baaba` ($n=5$): kiểm tra `primary_splits` và `complexity` | PASSED |
| 4 | `test_explain_cyk_long_string_complexity_formulas` | Chuỗi dài $n=12$: kiểm chứng công thức số ô, split, phép kết hợp | PASSED |
| 5 | `test_explain_cyk_ambiguous_grammar_detection` | Grammar mơ hồ `S -> S S \| a` với `aaa`: `is_ambiguous=True`, `total_derivation_count=2` | PASSED |
| 6 | `test_explain_cyk_ambiguity_only_in_child_subtree` | Mơ hồ chỉ nằm ở nhánh con (`root_derivation_count=1`, `total_derivation_count=2`) | PASSED |
| 7 | `test_explain_cyk_unknown_terminal_and_no_producer` | Terminal lạ ngoài $\Sigma$ và token không có luật sinh | PASSED |
| 8 | `test_explain_cyk_rejected_no_valid_combination` | Hàng cơ sở đầy đủ nhưng ô đích rỗng (`NO_VALID_COMBINATION`) | PASSED |
| 9 | `test_explain_cyk_input_error_model_and_type_validation` | `explain_cyk_input_error`, JSON serialization và `TypeError` | PASSED |
| 10 | `test_api_cyk_contract_accepted_rejected_ambiguous_and_errors` | API contract `POST /api/cyk` cho Accepted, Rejected, Ambiguous, Error, non-JSON, 413 | PASSED |

Kết quả chạy thực tế:
```powershell
.\.venv\Scripts\pytest.exe tests/test_cyk_explanation.py -v
# 10 passed

.\.venv\Scripts\pytest.exe -q
# 691 passed (trước bổ sung test nhánh con: 690 passed in 2.29s như ảnh minh chứng)
```

### Ảnh minh chứng kiểm thử
- Thư mục ảnh minh chứng: `docs/contributions/TV3/evidence/T17/`

![T17 tests 9 passed](../contributions/TV3/evidence/T17/01-t17-tests-9-passed.png)

![All tests 690 passed](../contributions/TV3/evidence/T17/02-all-tests-690-passed.png)

![PR #33 merged](../contributions/TV3/evidence/T17/03-pr33-merged.png)

![GitHub Actions CI passed](../contributions/TV3/evidence/T17/04-github-actions-passed.png)

---

## 6. Chuẩn bị bảo vệ (Oral Defense Q&A)

1. **Làm sao phân biệt chính xác giữa các nguyên nhân Rejected trong CYK?**
   - Kiểm tra lần lượt từ nguyên nhân sớm nhất: lỗi đầu vào (`INPUT_ERROR`) $\to$ chuỗi rỗng ($n=0$) $\to$ token ngoài $\Sigma$ (`UNKNOWN_TERMINAL`) / không có luật sinh terminal (`NO_TERMINAL_PRODUCER`) $\to$ ô hàng cơ sở rỗng (`EMPTY_BASE_CELL`) $\to$ ô đích rỗng do không ghép được cặp nhị phân (`NO_VALID_COMBINATION`, kèm độ dài lớn nhất còn sinh được biến) $\to$ ô đích khác rỗng nhưng thiếu $S$ (`START_SYMBOL_MISSING`).
2. **Tại sao `combination_checks` thực tế thường nhỏ hơn $n^3 \cdot |P|$?**
   - $O(n^3 \cdot |P|)$ là cận trên lý thuyết trong trường hợp xấu nhất khi mọi ô đều chứa nhiều biến. Thực tế với bảng DP thưa và chỉ mục luật `CNFRuleIndex` (T11), số phép ghép cặp thực tế `|T[i, k]| * |T[i+k, l-k]|` nhỏ hơn nhiều, giúp phản ánh chính xác hiệu năng thực thi.
3. **Cách phát hiện grammar mơ hồ (`is_ambiguous`) mà không cần dựng toàn bộ cây phân tích cú pháp?**
   - Duyệt BFS theo đồ thị backpointer bắt đầu từ `(0, n, S)`: nếu có bất kỳ nút `(start, length, variable)` nào nằm trên nhánh dẫn xuất hợp lệ có nhiều hơn 1 `CYKTraceEntry` (`len(entries) > 1`), văn phạm chắc chắn có ít nhất 2 cây dẫn xuất khác nhau cho chuỗi đang xét.


<a id="source-18"></a>

## Nguồn 18 - T18 - TV4

- Tài liệu gốc: [T18-backpointer.md](../contributions/TV4/T18-backpointer.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV4/T18-backpointer.md).
- Nhánh chính: `feature/T18-backpointer`.
- PR liên quan: [#34](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/34), [#35](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/35).
- Số dòng nguồn: 509.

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

![Kiểm thử thuật toán T18: 24 passed](../contributions/TV4/evidence/T18/01-t18-core-tests-24-passed.png)

### Metadata, tích hợp và API — 22 ca đạt

![Kiểm thử metadata và API: 22 passed](../contributions/TV4/evidence/T18/02-t18-metadata-api-tests-22-passed.png)

### Tổng hợp hai file — 46 ca đạt

![Tổng hợp kiểm thử T18: 46 passed](../contributions/TV4/evidence/T18/03-t18-tests-46-passed.png)

### Toàn bộ dự án — 737 ca đạt

![Kiểm thử toàn bộ dự án: 737 passed](../contributions/TV4/evidence/T18/04-all-tests.png)

### Coverage module dựng cây — 100%

![Coverage module dựng cây: 100%](../contributions/TV4/evidence/T18/05-t18-coverage.png)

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


<a id="source-19"></a>

## Nguồn 19 - T19 - TV4

- Tài liệu gốc: [T19-parse-tree-ui.md](../contributions/TV4/T19-parse-tree-ui.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV4/T19-parse-tree-ui.md).
- Nhánh chính: `feature/T19-parse-tree-ui`.
- PR liên quan: [#36](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/36), [#37](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/37).
- Số dòng nguồn: 638.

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
| [01-t19-tests-20-passed.png](../contributions/TV4/evidence/T19/01-t19-tests-20-passed.png) | Hai lệnh kiểm tra cú pháp JavaScript và 20 ca pytest T19 đạt | Template, tài nguyên và contract API phục vụ UI T19; có ca gọi bộ test Node.js |
| [02-t19-javascript-tests-6-passed.png](../contributions/TV4/evidence/T19/02-t19-javascript-tests-6-passed.png) | 6 test JavaScript đạt, không fail và không skip | Metadata, liên kết trace, hình học layout, epsilon, cây lệch 200 token và nhãn dài |
| [03-all-tests-757-passed.png](../contributions/TV4/evidence/T19/03-all-tests-757-passed.png) | Toàn bộ pytest đạt 757 ca | Bộ kiểm thử hiện có của dự án không phát hiện hồi quy tại lần chạy được chụp |

Một ca trong 20 test pytest gọi bộ 6 test Node.js. Không cộng thành
26 test pytest riêng của T19.

Các ảnh terminal không thay thế kiểm tra tương tác trực tiếp trong
trình duyệt và không phải báo cáo coverage JavaScript.

![Kiểm tra cú pháp JavaScript và 20 ca pytest T19 đạt](../contributions/TV4/evidence/T19/01-t19-tests-20-passed.png)

![Sáu test JavaScript đạt, không fail và không skip](../contributions/TV4/evidence/T19/02-t19-javascript-tests-6-passed.png)

![Toàn bộ dự án đạt 757 test pytest](../contributions/TV4/evidence/T19/03-all-tests-757-passed.png)

### 10.3. Grammar mơ hồ — Accepted, cây và backpointer

Đầu vào:

```text
S -> SS | a
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `aaaa`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%201.png) | Grammar, ký hiệu bắt đầu và chuỗi aaaa | Ghi nhận đầu vào để tái hiện ca kiểm tra |
| [ảnh 2.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%202.png) | Accepted, badge Mơ hồ, 3 lựa chọn tại gốc và tổng 5 cây | Minh chứng UI hiển thị kết luận và thông tin mơ hồ từ T17 |
| [ảnh 3.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%203.png) | Các split 1, 2, 3; hai đoạn nguồn và bảng thống kê | Minh chứng phần luật/điểm chia và complexity được trình bày trên giao diện |
| [ảnh 4.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%204.png) | Một cây có bốn lá a; các node nhiều backpointer được phân biệt màu | Minh chứng render một cây do T18 chọn và chú giải trạng thái node |
| [ảnh 5.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%205.png) | Inspector gốc S tại T[0, 4], production S → S S, split 1 và danh sách backpointer | Minh chứng liên kết node với production, tọa độ và các lựa chọn truy vết |
| [ảnh 6.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%206.png) | Văn phạm đã phân tích và bốn token a | Đối chiếu dữ liệu đầu vào đã được parser xử lý với dữ liệu hiển thị |
| [ảnh 7.png](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%207.png) | Các bước CNF giữ nguyên grammar S → S S hoặc a | Minh chứng bổ sung rằng phần hiển thị CFG/CNF có sẵn vẫn được giữ trong luồng tích hợp |

Số 3 là số lựa chọn trực tiếp tại gốc. Số 5 là tổng số cây đầy đủ do
backend cung cấp. UI không tự đếm lại hai giá trị này.

Ảnh inspector có tiêu đề danh sách gồm 3 backpointer; ảnh luật/điểm chia
thể hiện riêng cả ba split.

![Accepted và cảnh báo mơ hồ với 3 lựa chọn gốc, tổng 5 cây](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%202.png)

![Một cây được T18 chọn cho chuỗi aaaa](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%204.png)

![Inspector gốc S và thông tin backpointer](../contributions/TV4/evidence/T19/Grammar%20m%C6%A1%20h%E1%BB%93/%E1%BA%A3nh%205.png)

### 10.4. Grammar có epsilon — Chuỗi rỗng được chấp nhận

Đầu vào:

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `ε`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%201.png) | Grammar có luật epsilon và ô chuỗi nhập ε | Ghi nhận đầu vào của ca chuỗi rỗng |
| [ảnh 2.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%202.png) | Accepted, ký hiệu bắt đầu CNF S0, một cây và thống kê n = 0 | Minh chứng explanation và complexity cho trường hợp chuỗi rỗng |
| [ảnh 3.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%203.png) | Cây S0 → ε; inspector source epsilon, không có ô DP, split và ô con để trống | Minh chứng trực tiếp cách T19 render cây epsilon và xử lý tọa độ đặc biệt |
| [ảnh 4.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%204.png) | Chuỗi được nhận diện có độ dài 0; phần loại epsilon và luật đơn vị | Đối chiếu đầu vào rỗng với quá trình tạo ký hiệu bắt đầu CNF mới |
| [ảnh 5.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%205.png) | Các bước loại ký hiệu vô ích và thay terminal trong luật dài | Minh chứng bổ sung cho việc giữ phần hiển thị chuyển CNF có sẵn |
| [ảnh 6.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%206.png) | Nhị phân hóa và grammar CNF cuối cùng có S0 → ε | Đối chiếu nguồn production của cây epsilon với grammar CNF dùng cho CYK |

Ký hiệu bắt đầu của grammar gốc là S; sau chuyển CNF, backend sử dụng
S0 trong ca này. T19 hiển thị cây và ký hiệu do backend cung cấp.

![Cây epsilon và inspector không gán ô DP giả](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28accepted%29/%E1%BA%A3nh%203.png)

### 10.5. Grammar có epsilon — Chuỗi aab bị từ chối

Đầu vào:

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`.

Chuỗi kiểm tra: `aab`.

| Ảnh | Nội dung quan sát | Mục đích sử dụng |
| --- | --- | --- |
| [ảnh 1.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%201.png) | Grammar và chuỗi aab | Ghi nhận đầu vào để tái hiện ca Rejected |
| [ảnh 2.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%202.png) | Rejected, nguyên nhân NO_VALID_COMBINATION, ô đích rỗng và tổng số cây bằng 0 | Minh chứng UI hiển thị kết luận, nguyên nhân và thống kê từ T17 |
| [ảnh 3.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%203.png) | Thông báo không có cây, toolbar zoom bị vô hiệu; bên dưới vẫn có thông tin grammar/chuỗi | Minh chứng trạng thái cây khi Rejected và luồng hiển thị dữ liệu đầu vào |
| [ảnh 4.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%204.png) | Các bước chuyển CNF từ grammar ban đầu | Minh chứng bổ sung rằng chuỗi được xét trong luồng CFG → CNF → CYK |
| [ảnh 5.png](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%205.png) | Bước nhị phân hóa và grammar CNF cuối cùng | Đối chiếu grammar CNF dùng trong lần chạy Rejected |

Ở phiên bản được chụp, mã nguyên nhân được hiển thị trực tiếp.
Nếu đã bổ sung nhãn tiếng Việt, mã gốc có thể được giữ trong tooltip.

Ảnh không có cây chứng minh trạng thái Rejected đang hiển thị; riêng ảnh
này không chứng minh đầy đủ thao tác reset hoặc ngăn phản hồi đến muộn.
Các thao tác đó được ghi nhận riêng tại mục 9.3.

![Kết luận Rejected và nguyên nhân do T17 cung cấp](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%202.png)

![Rejected không có cây và toolbar zoom bị vô hiệu](../contributions/TV4/evidence/T19/Grammar%20epsilon%20%28rejected%29/%E1%BA%A3nh%203.png)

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
| [ảnh 1.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%201.png) | Grammar tạo cây lệch và chuỗi kiểm tra | Ghi nhận đầu vào để tái hiện ca cây sâu |
| [ảnh 2.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%202.png) | Accepted, n = 20, một cây và bảng complexity | Minh chứng explanation và thống kê cho chuỗi dài hơn các ví dụ nhỏ |
| [ảnh 3.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%203.png) | Cây lệch ở mức zoom 95%, có thanh cuộn ngang/dọc | Minh chứng bố trí cây sâu trong viewport có giới hạn kích thước |
| [ảnh 4.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%204.png) | Inspector gốc S tại T[0, 20], đoạn [1, 20], luật S → A B và hai ô con | Minh chứng metadata của node gốc và quy đổi chỉ số theo slide |
| [ảnh 5.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%205.png) | Parser nhận diện 20 token; các phần CFG/CNF tiếp tục hiển thị | Đối chiếu độ dài chuỗi và ghi nhận phần giao diện tích hợp có sẵn |
| [ảnh 6.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%206.png) | Grammar CNF cuối cùng giữ nguyên các luật | Đối chiếu các production xuất hiện trên cây với grammar CNF |
| [deep-node-inspector.png](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/deep-node-inspector.png) | Node B tại T[18, 2], đoạn [19, 20], chuỗi con ab, luật B → A B và hai ô con | Minh chứng chọn node sâu và cập nhật inspector theo node được chọn |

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

![Cây sâu với mức zoom 95% và thanh cuộn ngang/dọc](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/%E1%BA%A3nh%203.png)

![Inspector của node B tại T18,2 sau khi chọn node sâu](../contributions/TV4/evidence/T19/Grammar%20d%E1%BA%A1ng%20c%C3%A2y%20s%C3%A2u/deep-node-inspector.png)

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
- [T18 — Backpointer và parse tree](../contributions/TV4/T18-backpointer.md): cấu trúc cây, metadata truy vết và quy đổi chỉ số theo slide.
- Mã nguồn T17 trong repository: explanation model/API và complexity được cung cấp qua `POST /api/cyk`.
- Sipser, M. (2013). *Introduction to the Theory of Computation*
  (3rd ed.). Cengage Learning. ISBN 9781133187790.
  [Thông tin từ nhà xuất bản](https://www.cengage.com/c/introduction-to-the-theory-of-computation-3e-sipser/9781133187790).


<a id="source-20"></a>

## Nguồn 20 - T20 - TV4

- Tài liệu gốc: [T20-cyk-table-ui.md](../contributions/TV4/T20-cyk-table-ui.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV4/T20-cyk-table-ui.md).
- Nhánh chính: `feature/T20-cyk-table-ui`.
- PR liên quan: [#38](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/38), [#39](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/39).
- Số dòng nguồn: 454.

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

![Ví dụ 1 — Văn phạm đơn giản và chuỗi ab](../contributions/TV4/evidence/T20/test%20UI/example%201-%20don%20gian.png)

**Kết quả:**

![Ví dụ 1 — Bảng 3 ô, hai ô nguồn và inspector](../contributions/TV4/evidence/T20/test%20UI/example%201%20result.png)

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

![Ví dụ 2 — Văn phạm CYK kinh điển và chuỗi baaba](../contributions/TV4/evidence/T20/test%20UI/example%202%20cyk%20kinh%20dien.png)

**Kết quả:**

![Ví dụ 2 — Bảng tam giác 15 ô và tập biến ở ô gốc](../contributions/TV4/evidence/T20/test%20UI/example%202%20result.png)

### 7.3. Ví dụ 3 — Văn phạm mơ hồ, chuỗi aaaa

```text
S -> SS | a
```

Ký hiệu bắt đầu: `S`. Chuỗi: `aaaa`.

Ảnh kết quả ở bước **14/14**, bảng có 10 ô; mọi ô chứa `{ S }`. Ô gốc `T[0, 4]` đã xét 3/3 điểm chia. Inspector liệt kê 3 entry cho luật `S → S S`, tương ứng các split khác nhau.

Mục đích: chứng minh một ô có nhiều lựa chọn điểm chia và giao diện hiển thị các backpointer của văn phạm mơ hồ. Ảnh là trạng thái cuối; tính đúng của hoàn tác nhiều đóng góp được kiểm tra riêng trong test Node, không suy ra từ ảnh này.

**Dữ liệu nhập:**

![Ví dụ 3 — Văn phạm mơ hồ và chuỗi aaaa](../contributions/TV4/evidence/T20/test%20UI/example%203-van-pham-mo-ho.png)

**Kết quả:**

![Ví dụ 3 — Bảng mơ hồ và nhiều lựa chọn split](../contributions/TV4/evidence/T20/test%20UI/example%203%20result.png)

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

![Ví dụ 4 — Chuỗi ax có terminal ngoài văn phạm](../contributions/TV4/evidence/T20/test%20UI/example%204%20chuoi%20bi%20tu%20choi.png)

**Kết quả:**

![Ví dụ 4 — Ô token x và ô gốc rỗng](../contributions/TV4/evidence/T20/test%20UI/example%204%20result.png)

### 7.5. Ví dụ 5 — Chuỗi rỗng epsilon

```text
S -> a S b | ε
```

Ký hiệu bắt đầu: `S`. Chuỗi: `ε`.

Ảnh kết quả hiển thị **0/0**, thông báo chuỗi có 0 token nên không tạo bảng tam giác hoặc ô DP. Các nút điều khiển bị vô hiệu hóa. Phía dưới vẫn có cây T19 `S0 → ε`, với inspector xác nhận không có ô DP cho epsilon.

Mục đích: chứng minh xử lý chuỗi rỗng đúng và T20 cùng tồn tại với cây T19.

**Dữ liệu nhập:**

![Ví dụ 5 — Văn phạm có epsilon và chuỗi rỗng](../contributions/TV4/evidence/T20/test%20UI/example%205%20chuoi%20epsilon.png)

**Kết quả:**

![Ví dụ 5 — Không tạo bảng DP giả và vẫn có cây epsilon](../contributions/TV4/evidence/T20/test%20UI/example%205%20result.png)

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

![Ví dụ 6 — Văn phạm và chuỗi aaab gồm 4 token](../contributions/TV4/evidence/T20/test%20UI/example%206%204-token.png)

**Kết quả:**

![Ví dụ 6 — Bảng 10 ô, 14 bước và inspector ô gốc](../contributions/TV4/evidence/T20/test%20UI/example%206%20result.png)

### 7.7. Kiểm tra nút Reset bước

Sử dụng văn phạm và chuỗi `ab` của ví dụ 1. Sau khi có kết quả, bấm **Xem toàn bộ** rồi **Reset bước**.

Ảnh minh chứng ghi nhận:

- Tiến độ trở về **Bước 0/3**.
- Cả ba ô hiển thị `—` và nhãn **Chưa xét**, không còn màu nguồn/đích của bước cuối.
- Ô đang chọn là `T[0, 1]`; inspector ghi `start = 0`, `length = 1`, đoạn `[1, 1]`, chuỗi con `a` và trạng thái Chưa xét.
- Inspector không còn danh sách luật của các bước đã thực hiện.
- Nút Trước và Reset bước bị vô hiệu hóa tại bước 0; Tiếp theo và Xem toàn bộ còn sử dụng được.

Mục đích: chứng minh thao tác đặt lại phần trình diễn, phân biệt trạng thái chưa xét với tập biến rỗng và cập nhật lại inspector.

![Reset bước — Bảng ab trở về 0/3, các ô chưa xét](../contributions/TV4/evidence/T20/test%20UI/test%20nut%20reset%20buoc.png)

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

![Bảng lớn 20 token — 1.350 bước và khung cuộn hai chiều](../contributions/TV4/evidence/T20/test%20UI/test%20bang%20lon%2020%20token.png)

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

![12 test Node đều đạt](../contributions/TV4/evidence/T20/15-t20-node-tests-12-passed.png)

**Test tích hợp T20:**

![15 test T20 đều đạt](../contributions/TV4/evidence/T20/16-t20-ui-tests-15-passed.png)

**Test toàn bộ dự án:**

![Toàn bộ dự án có 772 test đạt](../contributions/TV4/evidence/T20/17-all-tests-772-passed.png)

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


<a id="source-21"></a>

## Nguồn 21 - T21A - TV4

- Tài liệu gốc: [T21-tich-hop-docker.md](../contributions/TV4/T21-tich-hop-docker.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV4/T21-tich-hop-docker.md).
- Nhánh chính: `feature/T21-tich-hop-docker`.
- PR liên quan: [#40](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/40).
- Số dòng nguồn: 243.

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
| [T21A-demo-script.md](../contributions/TV4/T21A-demo-script.md) | Kịch bản và lời dẫn demo 9 phút |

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
| Điều khiển request của giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) |
| Tích hợp T21A | 44 test pytest đạt trong 1,02 giây | [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) |
| Toàn bộ bộ kiểm thử Python của dự án | 816 test pytest đạt trong 2,36 giây | [13-all-tests-816-passed.png](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png) |

44 test T21A nằm trong tổng 816 test pytest. Trong 44 test T21A có một test gọi bộ 8 test Node; không cộng các nhóm này thành tổng test độc lập. Lần kiểm tra gộp ba bộ Node của T19/T20/T21A trước đó đạt 26 test; ảnh 11 chỉ minh chứng riêng 8 test Node T21A. Thời gian trên là số đo của lần chạy trong ảnh, có thể khác khi chạy lại. Node là yêu cầu kiểm tra T21A: thiếu Node sẽ báo lỗi thay vì bỏ qua kiểm thử.

![T21A — 8 test Node đạt, không có test thất bại hoặc bị bỏ qua](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png)

![T21A — 44 test tích hợp pytest đạt](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png)

![Toàn bộ dự án — 816 test pytest đạt](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png)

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

Sử dụng cùng grammar `S -> a S b | ε` trong [t21-anbn.jff](../contributions/TV4/evidence/T21/jflap/t21-anbn.jff), ký hiệu bắt đầu S. Có hai hình thức đối chứng:

- **Trên cửa sổ JFLAP 7.1:** mở file grammar, chọn Input → Multiple Brute Force Parse, nhập aabb và aab, bấm Run Inputs. Kết quả lần lượt là Accept và Reject, đã lưu ảnh thực tế.
- **Qua Java:** gọi trực tiếp `grammar.parse.BruteParser` trong JFLAP7.1.jar và so sánh với API ứng dụng cho ba ca aabb, aab và epsilon. Kết quả lưu trong verification.json.

| Chuỗi | JFLAP GUI | JFLAP qua Java | API ứng dụng | Kết luận |
| --- | --- | --- | --- | --- |
| aabb | Accept | Accepted | Accepted | Khớp cả hai cách đối chứng |
| aab | Reject | Rejected | Rejected | Khớp cả hai cách đối chứng |
| ε | — | Accepted | Accepted | Khớp đối chứng qua Java |

Ảnh GUI minh chứng hai chuỗi không rỗng; ca epsilon dùng bản ghi Java. Ký hiệu lambda trong luật JFLAP tương ứng epsilon của ứng dụng.

![JFLAP 7.1 — aabb được chấp nhận, aab bị từ chối](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png)

Bản ghi gốc: [verification.json](../contributions/TV4/evidence/T21/jflap/verification.json). File có stdout thực tế, thời điểm, SHA-256 của jar và jff. Jar là công cụ ngoài repository, không chép vào source bàn giao.

Chạy lại trên Windows (đổi đường dẫn theo máy):

```powershell
.\.venv\Scripts\python.exe scripts/verify_t21_jflap.py --jar "C:\Users\khanh\Downloads\JFLAP7.1.jar" --java "C:\Program Files\Java\jdk-17\bin\java.exe"
```

Cần JDK hỗ trợ chạy Java source file. Trên máy kiểm tra, dùng đường dẫn JDK trực tiếp vì alias java của Oracle không chạy ổn định. Script dùng đường dẫn nguồn tương đối để tránh lỗi source launcher với đường dẫn Windows có dấu.

## 8. Demo và bản dự phòng

Ba ca chính và thời lượng nằm trong [kịch bản demo](../contributions/TV4/T21A-demo-script.md). Ngôn ngữ demo là `a^n b^n`, n >= 0. Accepted và Rejected là kết quả membership; lỗi grammar là lỗi đầu vào, được trình bày riêng.

Phương án dự phòng sử dụng bộ ảnh giao diện đã chụp trong [thư mục minh chứng T21](../contributions/TV4/evidence/T21). Trước buổi trình bày, lưu thư mục này trên máy và mở sẵn các ảnh sau:

| Nội dung trình bày | Ảnh dự phòng |
| --- | --- |
| Accepted với aabb | [01-demo-accepted.jpg](../contributions/TV4/evidence/T21/01-demo-accepted.jpg) |
| Bảng CYK và điểm chia | [02-demo-bang-cyk.jpg](../contributions/TV4/evidence/T21/02-demo-bang-cyk.jpg) |
| Cây dẫn xuất của aabb | [03-demo-cay-dan-xuat.jpg](../contributions/TV4/evidence/T21/03-demo-cay-dan-xuat.jpg) |
| Rejected với aab | [04-demo-rejected.jpg](../contributions/TV4/evidence/T21/04-demo-rejected.jpg) |
| Grammar thiếu mũi tên | [05-demo-grammar-sai.jpg](../contributions/TV4/evidence/T21/05-demo-grammar-sai.jpg) |
| Chạy lại thành công sau khi sửa lỗi | [06-phuc-hoi-sau-loi.jpg](../contributions/TV4/evidence/T21/06-phuc-hoi-sau-loi.jpg) |

Nếu server hoặc công cụ trình diễn gặp sự cố, mở các ảnh theo thứ tự để tiếp tục giải thích đầu vào, kết quả và cách xử lý lỗi. Nêu rõ đây là ảnh kết quả đã chạy trước đó. Phần đối chứng JFLAP dùng [ảnh GUI hai ca](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png), [bản ghi verification.json](../contributions/TV4/evidence/T21/jflap/verification.json) và [file grammar jff](../contributions/TV4/evidence/T21/jflap/t21-anbn.jff).

## 9. Minh chứng

Thư mục có 13 ảnh: 9 ảnh giao diện ứng dụng, 1 ảnh đối chứng JFLAP và 3 ảnh kết quả kiểm thử. File grammar `.jff` và bản ghi `verification.json` được lưu riêng trong thư mục `jflap/`.

| Ảnh | Mục đích |
| --- | --- |
| [01-demo-accepted.jpg](../contributions/TV4/evidence/T21/01-demo-accepted.jpg) | Kết luận Accepted và giải thích |
| [02-demo-bang-cyk.jpg](../contributions/TV4/evidence/T21/02-demo-bang-cyk.jpg) | Bảng 4 token, 14 bước và inspector |
| [03-demo-cay-dan-xuat.jpg](../contributions/TV4/evidence/T21/03-demo-cay-dan-xuat.jpg) | Cây CNF cho aabb |
| [04-demo-rejected.jpg](../contributions/TV4/evidence/T21/04-demo-rejected.jpg) | Kết luận Rejected cho aab |
| [05-demo-grammar-sai.jpg](../contributions/TV4/evidence/T21/05-demo-grammar-sai.jpg) | Lỗi thiếu mũi tên và gợi ý sửa |
| [06-phuc-hoi-sau-loi.jpg](../contributions/TV4/evidence/T21/06-phuc-hoi-sau-loi.jpg) | Chạy thành công sau khi sửa lỗi |
| [07-timeout-30-giay.jpg](../contributions/TV4/evidence/T21/07-timeout-30-giay.jpg) | Thông báo timeout thực tế |
| [08-phan-hoi-khong-json.jpg](../contributions/TV4/evidence/T21/08-phan-hoi-khong-json.jpg) | Xử lý phản hồi không hợp lệ |
| [09-gioi-han-token.jpg](../contributions/TV4/evidence/T21/09-gioi-han-token.jpg) | Chặn 61 token bằng thông báo rõ ràng |
| [10-jflap-test-accepted-rejected.png](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png) | Grammar và kết quả aabb Accept, aab Reject trực tiếp trên cửa sổ JFLAP |
| [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) | 8 test Node T21A đạt: lỗi kết nối, JSON, timeout, hủy request, phản hồi cũ và phục hồi giao diện |
| [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) | 44 test tích hợp T21A đạt, gồm hợp đồng API, pipeline, giới hạn xử lý và kiểm tra bộ Node |
| [13-all-tests-816-passed.png](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png) | Toàn bộ 816 test pytest của dự án đạt |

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


<a id="source-22"></a>

## Nguồn 22 - T21A-DEMO - TV4

- Tài liệu gốc: [T21A-demo-script.md](../contributions/TV4/T21A-demo-script.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV4/T21A-demo-script.md).
- Nhánh chính: `feature/T21-tich-hop-docker`.
- PR liên quan: [#40](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/40).
- Số dòng nguồn: 73.

# T21A — Kịch bản demo 9 phút

Chuẩn bị ứng dụng local ở `http://127.0.0.1:5000`, mở sẵn file JFLAP và bộ ảnh trong [thư mục minh chứng T21](../contributions/TV4/evidence/T21) để dùng dự phòng. Dữ liệu chính dùng cùng một văn phạm, ký hiệu bắt đầu `S`:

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

Mở [t21-anbn.jff](../contributions/TV4/evidence/T21/jflap/t21-anbn.jff), chọn Input → Multiple Brute Force Parse, nhập `aabb` và `aab`, rồi bấm Run Inputs. Chỉ hai ca này được trình diễn trên cửa sổ JFLAP:

| Chuỗi | Kết quả trên cửa sổ JFLAP |
| --- | --- |
| aabb | Accept |
| aab | Reject |

Minh chứng thực tế: [ảnh JFLAP Accepted/Rejected](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png).

Ca epsilon được đối chứng riêng bằng **BruteParser trong JFLAP7.1.jar qua Java headless**. [Bản ghi gốc](../contributions/TV4/evidence/T21/jflap/verification.json) chứa ba ca aabb, aab và epsilon, kết quả API tương ứng và stdout. Khi trình bày, phân biệt ảnh GUI hai ca với bản ghi Java ba ca. Ký hiệu lambda trong luật JFLAP tương ứng epsilon của ứng dụng.

## 4. Phương án dự phòng

Nếu server hoặc JFLAP gặp sự cố, dùng bộ ảnh đã chụp để tiếp tục trình bày:

1. Mở [ảnh Accepted](../contributions/TV4/evidence/T21/01-demo-accepted.jpg), giải thích kết quả aabb.
2. Mở [ảnh bảng CYK](../contributions/TV4/evidence/T21/02-demo-bang-cyk.jpg) và [ảnh cây](../contributions/TV4/evidence/T21/03-demo-cay-dan-xuat.jpg), chỉ ô đích, điểm chia và dãy lá.
3. Mở [ảnh Rejected](../contributions/TV4/evidence/T21/04-demo-rejected.jpg), giải thích vì sao aab bị từ chối.
4. Mở [ảnh grammar sai](../contributions/TV4/evidence/T21/05-demo-grammar-sai.jpg) và [ảnh phục hồi](../contributions/TV4/evidence/T21/06-phuc-hoi-sau-loi.jpg), trình bày cách báo lỗi và chạy lại sau khi sửa.
5. Mở [ảnh JFLAP hai ca](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png) để trình bày Accept/Reject; dùng [bản ghi Java](../contributions/TV4/evidence/T21/jflap/verification.json) khi cần giải thích kết quả chuỗi rỗng.

Lưu các file trên máy trước buổi trình bày để mở được khi không có mạng hoặc server. Khi dùng phương án này, nói rõ đang trình bày ảnh kết quả đã chạy trước đó; các thao tác tiến/lùi và chọn ô được giải thích dựa trên ảnh.

Không dùng chuỗi dài làm phần demo chính. Với bảng lớn, dùng Xem toàn bộ thay vì bấm qua hàng nghìn bước. Có thể dùng `ε` hoặc `S -> SS | a` với `aaaa` khi cần trả lời thêm về trường hợp biên/mơ hồ.

## 5. Minh chứng kiểm thử khi được hỏi

Mở sẵn ba ảnh terminal đã chụp để trình bày kết quả; không cần chạy lại toàn bộ bộ test trong phần demo 9 phút.

| Nội dung | Kết quả trong ảnh | Ảnh minh chứng |
| --- | --- | --- |
| Xử lý request và phục hồi giao diện T21A | 8 test Node đạt, 0 thất bại, 0 bỏ qua | [11-t21-node-8-passed.png](../contributions/TV4/evidence/T21/11-t21-node-8-passed.png) |
| Tích hợp T21A | 44 test pytest đạt | [12-t21-integration-44-passed.png](../contributions/TV4/evidence/T21/12-t21-integration-44-passed.png) |
| Kiểm thử toàn dự án | 816 test pytest đạt | [13-all-tests-816-passed.png](../contributions/TV4/evidence/T21/13-all-tests-816-passed.png) |

44 test T21A thuộc tổng 816 test pytest; một test T21A gọi bộ 8 test Node. Khi trả lời, nêu từng phạm vi và không cộng ba số thành tổng test độc lập. Bộ Node kiểm tra mã JavaScript với DOM/HTTP giả lập; các ảnh giao diện và thao tác demo minh chứng phần hiển thị thực tế. Đây là kết quả chạy trên máy cục bộ; việc TV1 tiếp nhận source và kết quả Docker/CI được xác nhận riêng trong [tài liệu bàn giao T21A](../contributions/TV4/T21-tich-hop-docker.md).


<a id="source-23"></a>

## Nguồn 23 - T21B - TV1

- Tài liệu gốc: [T21B-docker-ci.md](../contributions/TV1/T21B-docker-ci.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV1/T21B-docker-ci.md).
- Nhánh chính: `feature/T21B-docker-ci`.
- PR liên quan: [#41](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/41).
- Số dòng nguồn: 179.

# T21B — Kiểm chứng Docker runtime và hoàn thiện CI

## 1. Thông tin chung

- Thành viên thực hiện: TV1 — Trần Võ Thanh Ngân
- Nhánh: `feature/T21B-docker-ci`
- Nhánh nền: `develop`
- Mốc nền đã kiểm tra: `68258b5`
- Ngày kiểm chứng: 12/12/2026
- Task liên quan: T21A — tích hợp Docker
- PR T21A: PR #40

## 2. Mục tiêu

T21B tiếp nhận kết quả của T21A và kiểm chứng rằng sản phẩm:

1. Build được thành Docker image.
2. Chạy được trong container bằng người dùng không có quyền root.
3. Có trạng thái health check hợp lệ.
4. Truy cập được giao diện và các API qua cổng `5000`.
5. Thực hiện đúng quy trình CFG → CNF → CYK.
6. Xử lý đúng trường hợp chấp nhận, từ chối và dữ liệu sai.
7. Chạy đầy đủ kiểm thử Python và JavaScript trên CI.

## 3. Môi trường kiểm chứng

- Hệ điều hành máy kiểm tra: Windows
- Docker Desktop: `4.52.0`
- Docker Engine: `29.0.1`
- Kiến trúc container: `linux/amd64`
- Python trong image: `3.11-slim`
- Node.js trên CI: `22`
- Cổng ứng dụng: `5000`

## 4. Kiểm chứng Docker runtime

### 4.1. Build image

```powershell
docker build -t cfg-cnf-cyk-visualizer:t21b .
```

Kết quả: build thành công và tạo image `cfg-cnf-cyk-visualizer:t21b`.

Minh chứng: [01-docker-build-success.png](../contributions/TV1/evidence/T21B/01-docker-build-success.png)

### 4.2. Khởi chạy container

```powershell
docker run --detach --name cfg-cnf-cyk-t21b --publish 5000:5000 cfg-cnf-cyk-visualizer:t21b
docker ps
docker inspect --format '{{.State.Health.Status}}' cfg-cnf-cyk-t21b
```

Kết quả:

- Container chạy ổn định.
- Cổng `5000` được ánh xạ thành công.
- Trạng thái Docker health check là `healthy`.

Minh chứng: [02-container-healthy.png](../contributions/TV1/evidence/T21B/02-container-healthy.png)

### 4.3. Kiểm tra health API

```powershell
Invoke-RestMethod http://127.0.0.1:5000/health
```

Kết quả API:

```text
service                 status
cfg-cnf-cyk-visualizer  healthy
```

Minh chứng: [03-health-api.png](../contributions/TV1/evidence/T21B/03-health-api.png)

## 5. Kiểm chứng chức năng trong container

Văn phạm sử dụng:

```text
S -> a S b | ε
```

### 5.1. Chuỗi được chấp nhận

Với chuỗi `aabb`, hệ thống chuyển văn phạm sang CNF, CYK trả về `Accepted`, đồng thời giao diện hiển thị bảng CYK và cây dẫn xuất. Kết quả tại ô đích chứa ký hiệu bắt đầu sau chuẩn hóa.

Minh chứng: [04-docker-accepted-recovery.png](../contributions/TV1/evidence/T21B/04-docker-accepted-recovery.png)

### 5.2. Chuỗi bị từ chối

Với chuỗi `aab`, CYK trả về `Rejected`. Ô đích của bảng CYK là tập rỗng, trong khi các bước xét và điểm chia vẫn được hiển thị đầy đủ.

Minh chứng kết luận: [05-docker-rejected-result.png](../contributions/TV1/evidence/T21B/05-docker-rejected-result.png)

Minh chứng bảng CYK: [05-docker-rejected-table.png](../contributions/TV1/evidence/T21B/05-docker-rejected-table.png)

### 5.3. Dữ liệu văn phạm không hợp lệ

Dữ liệu thử:

```text
S a S b
```

Hệ thống không chạy thuật toán với dữ liệu sai, thông báo đúng vị trí lỗi tại dòng 1, cột 1, phân loại lỗi là `Thiếu mũi tên` và đưa ra gợi ý cú pháp hợp lệ.

Minh chứng: [06-docker-grammar-error.png](../contributions/TV1/evidence/T21B/06-docker-grammar-error.png)

### 5.4. Phục hồi sau lỗi

Sau khi sửa văn phạm về dạng hợp lệ và chạy lại chuỗi `aabb`, hệ thống tiếp tục trả về `Accepted` mà không cần tải lại trang. Điều này xác nhận lỗi đầu vào không làm giao diện bị khóa hoặc làm hỏng trạng thái của lần chạy tiếp theo.

Minh chứng: [04-docker-accepted-recovery.png](../contributions/TV1/evidence/T21B/04-docker-accepted-recovery.png)

## 6. Kết quả kiểm thử

### 6.1. Kiểm thử Python

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Kết quả: `816 passed in 2.86s`.

Minh chứng: [07-python-816-passed.png](../contributions/TV1/evidence/T21B/07-python-816-passed.png)

### 6.2. Kiểm thử JavaScript

```powershell
node --test tests/*.cjs
```

Kết quả: `26` kiểm thử đạt, `0` kiểm thử thất bại.

Minh chứng: [08-node-26-passed.png](../contributions/TV1/evidence/T21B/08-node-26-passed.png)

## 7. Cập nhật CI

Workflow `.github/workflows/ci.yml` được bổ sung:

1. Cài đặt Node.js 22 bằng `actions/setup-node@v4`.
2. Chạy kiểm thử JavaScript bằng `node --test tests/*.cjs`.
3. Chạy kiểm thử Python bằng `python -m pytest -v`.
4. Giữ job `docker-build` để xác nhận Docker image build được trên môi trường CI.

Minh chứng thay đổi cấu hình: [09-ci-node-setup-diff.png](../contributions/TV1/evidence/T21B/09-ci-node-setup-diff.png)

Trạng thái GitHub Actions sẽ được xác nhận sau khi đẩy nhánh lên GitHub và mở pull request.

## 8. Đánh giá kết quả T21A

Qua kiểm chứng T21B, kết quả của T21A đáp ứng các yêu cầu chính:

- Docker image build thành công.
- Container khởi động và đạt trạng thái `healthy`.
- Ứng dụng truy cập được qua cổng `5000`.
- Health API hoạt động đúng.
- Quy trình CFG → CNF → CYK hoạt động trong container.
- Giao diện xử lý đúng trường hợp Accepted, Rejected và dữ liệu không hợp lệ.
- Hệ thống phục hồi được sau lỗi đầu vào.
- Toàn bộ kiểm thử Python và JavaScript đều vượt qua.

Vì vậy, TV1 chấp nhận phần tích hợp Docker của T21A trong phạm vi kiểm chứng cục bộ.

## 9. Hạn chế và công việc còn lại

- Cần xác nhận các job GitHub Actions chuyển sang trạng thái xanh sau khi mở pull request.
- Timeout phía trình duyệt chỉ ngừng chờ phản hồi, không trực tiếp hủy tác vụ đang chạy trên máy chủ.
- JFLAP không được cài trong Docker image vì chỉ dùng làm công cụ đối chứng độc lập, không phải thành phần chạy của sản phẩm.
- Cần lưu thêm ảnh GitHub Actions sau khi toàn bộ job CI hoàn tất.

## 10. Kết luận

T21B đã hoàn thành kiểm chứng Docker runtime trên máy cục bộ và bổ sung kiểm thử JavaScript vào CI. Docker image, container, health check, giao diện, API và quy trình CFG → CNF → CYK đều hoạt động đúng. Bộ kiểm thử đạt `816/816` kiểm thử Python và `26/26` kiểm thử JavaScript.

Task được xem là hoàn tất sau khi GitHub Actions của pull request chạy xanh và minh chứng CI được bổ sung.


<a id="source-24"></a>

## Nguồn 24 - T22 - TV5

- Tài liệu gốc: [T22-test-runner.md](../contributions/TV5/T22-test-runner.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV5/T22-test-runner.md).
- Nhánh chính: `feature/T22-test-runner`.
- PR liên quan: [#42](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/42).
- Số dòng nguồn: 699.

# T22 - Test Matrix và Test Runner tổng

## 1. Thông tin nhiệm vụ

| Thuộc tính | Nội dung |
|---|---|
| Mã nhiệm vụ | T22 |
| Thành viên | Tuấn - TV5 |
| Nhánh phát triển | `feature/T22-test-runner` |
| Commit nền | `01fe99dd2bad2f7688f9e15d280ede21de4aa8ca` |
| Nội dung | Xây dựng test matrix và test runner tổng |
| Yêu cầu liên quan | R21 - Test runner và kết quả tổng |
| Ngày kiểm thử | 12/12/2026 |
| Trạng thái | Hoàn thành triển khai và kiểm thử local |

## 2. Mục tiêu và phạm vi

T22 xây dựng bộ kiểm thử tổng hợp cho hệ thống CFG-CNF-CYK Visualizer nhằm đánh giá tính đúng đắn, ổn định và khả năng tái lập kết quả của toàn bộ ứng dụng.

Các mục tiêu chính:

- Tập trung kiểm thử Parser, CNF, CYK, parse tree, API và giao diện JavaScript.
- Chuẩn hóa dữ liệu kiểm thử bằng JSON fixture và mã ca kiểm thử.
- Bổ sung tối thiểu 18 ca kiểm thử có ý nghĩa.
- Kiểm chứng tính xác định của CNF, CYK và cây phân tích.
- Kiểm chứng Grammar đầu vào không bị thay đổi trong quá trình xử lý.
- Xây dựng runner thực thi toàn bộ bộ kiểm thử bằng một lệnh.
- Xuất báo cáo Pass/Fail, thời gian, module và thông tin lỗi.
- Kiểm chứng khả năng phát hiện lỗi, chạy lặp lại và tái lập trên môi trường sạch.

T22 sử dụng các thuật toán và giao diện hiện có của dự án, không triển khai lại hoặc thay đổi thuật toán của các thành viên khác.

## 3. Cấu trúc triển khai

| File | Chức năng |
|---|---|
| `tests/fixtures/t22_cases.json` | Dữ liệu của 25 ca kiểm thử Matrix |
| `tests/test_t22_matrix.py` | Kiểm thử Parser, CNF, CYK và API |
| `tests/test_t22_determinism.py` | Kiểm thử determinism và mutation |
| `tests/test_t22_runner.py` | Kiểm thử chức năng của Test Runner |
| `scripts/run_tests.py` | Điều phối toàn bộ Python và JavaScript tests |
| `.gitignore` | Loại trừ thư mục báo cáo tự sinh |
| `docs/contributions/TV5/T22-test-runner.md` | Tài liệu bàn giao |
| `docs/contributions/TV5/evidence/T22/` | Báo cáo và ảnh minh chứng |

## 4. Kiến trúc Test Runner

### 4.1. Luồng thực thi

```mermaid
flowchart TD
    A[Run Test Runner] --> B[Read Environment]
    B --> C[Run Python Pytest]
    C --> D[Run JavaScript Node Tests]
    D --> E[Read JUnit XML]
    E --> F[Classify Tests by Module]
    F --> G[Aggregate Test Results]
    G --> H[Generate JSON and Markdown]
    H --> I{All Suites Passed?}
    I -->|Yes| J[Exit Code 0]
    I -->|No| K[Exit Code 1]
```

### 4.2. Cơ chế thực hiện

Runner sử dụng thư viện chuẩn của Python để khởi tạo subprocess, thực thi các bộ kiểm thử và đọc kết quả JUnit XML.

Python tests được thực thi bằng Pytest. JavaScript tests được phát hiện tự động thông qua các file `.cjs` trong thư mục `tests` và thực thi bằng Node.js Test Runner.

Kết quả được phân loại theo module, bao gồm Parser, CNF, CYK, Parse Tree, API, Integration, UI và các nhóm kiểm thử riêng của T22.

Runner không phụ thuộc vào việc tìm kiếm chuỗi `passed` trong Terminal mà đọc dữ liệu kiểm thử có cấu trúc từ JUnit XML.

### 4.3. Các hàm chính

| Hàm | Chức năng |
|---|---|
| `classify_module()` | Phân loại module kiểm thử |
| `count_results()` | Thống kê trạng thái test |
| `parse_junit()` | Đọc báo cáo JUnit XML |
| `run_command()` | Thực thi subprocess và lưu log |
| `finalize_suite()` | Xác định trạng thái bộ kiểm thử |
| `run_python()` | Chạy toàn bộ Python tests |
| `run_javascript()` | Chạy JavaScript tests |
| `environment_info()` | Thu thập thông tin môi trường |
| `group_results()` | Tổng hợp kết quả theo nhóm |
| `run_all()` | Điều phối một lượt kiểm thử |
| `markdown_report()` | Tạo báo cáo Markdown |
| `write_reports()` | Lưu báo cáo JSON và Markdown |
| `print_summary()` | Hiển thị kết quả trên Terminal |
| `main()` | Xử lý tham số và điều phối Runner |

### 4.4. Quy tắc xác định trạng thái

| Trạng thái | Ý nghĩa |
|---|---|
| PASS | Ca kiểm thử thực thi thành công |
| FAIL | Ca kiểm thử không đạt kỳ vọng |
| ERROR | Có lỗi trong quá trình thực thi hoặc thiết lập test |
| SKIP | Ca kiểm thử bị bỏ qua |

Runner áp dụng chính sách nghiêm ngặt: chỉ báo PASS khi các bộ kiểm thử thực thi thành công, có dữ liệu kết quả và không xuất hiện FAIL, ERROR hoặc SKIP.

Các lỗi như thiếu Node.js, thiếu file báo cáo, XML không hợp lệ, timeout hoặc subprocess trả exit code khác 0 đều khiến bộ kiểm thử không được đánh dấu PASS.

## 5. Chuẩn hóa dữ liệu kiểm thử

Dữ liệu kiểm thử Matrix được lưu trong `tests/fixtures/t22_cases.json`.

Mỗi ca kiểm thử có mã định danh, module, mô tả, dữ liệu đầu vào và kết quả kỳ vọng. Các trường như chuỗi kiểm tra, API endpoint và start symbol được bổ sung tùy theo mục tiêu của từng ca.

Ví dụ:

```json
{
  "id": "T22-01",
  "module": "parser",
  "description": "Parse CFG hop le",
  "grammar": "S -> AB\nA -> a\nB -> b",
  "expected": {
    "success": true,
    "variables": ["A", "B", "S"],
    "terminals": ["a", "b"],
    "production_count": 3
  }
}
```

Test Matrix sử dụng `pytest.mark.parametrize` để thực thi các ca kiểm thử từ fixture. Việc tách dữ liệu khỏi logic kiểm thử giúp dễ mở rộng, bảo trì và đối chiếu kết quả.

## 6. Test Matrix

### 6.1. Parser và Diagnostics

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-01 | Parse CFG hợp lệ | Đúng biến, terminal và số luật | PASS |
| T22-02 | Unicode arrow | Chuẩn hóa thành công | PASS |
| T22-03 | Thiếu dấu mũi tên | MISSING_ARROW | PASS |
| T22-04 | Biến chưa định nghĩa | UNDEFINED_VARIABLE | PASS |
| T22-05 | Start symbol sai | INVALID_START_SYMBOL | PASS |

Kết quả: 5/5 PASS.

### 6.2. CNF Pipeline

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-06 | Loại epsilon | CNF hợp lệ, bảo toàn các chuỗi kiểm tra | PASS |
| T22-07 | Loại luật đơn vị | Không còn unit production | PASS |
| T22-08 | Loại non-generating | Loại biến không sinh được | PASS |
| T22-09 | Loại unreachable | Loại ký hiệu không tiếp cận | PASS |
| T22-10 | Thay terminal | Luật sinh đúng cấu trúc CNF | PASS |
| T22-11 | Nhị phân hóa | RHS có độ dài không quá 2 | PASS |
| T22-12 | Grammar đã là CNF | Không thay đổi Grammar | PASS |
| T22-13 | Ngôn ngữ rỗng | Không còn luật sinh, xử lý ổn định | PASS |

Kết quả: 8/8 PASS.

Ngoài việc kiểm tra cấu trúc CNF, các test còn kiểm tra các chuỗi được chấp nhận và bị từ chối, tính generating, reachable và sự bất biến của Grammar ban đầu.

Việc kiểm tra trên tập hữu hạn chuỗi cung cấp minh chứng thực nghiệm nhưng không thay thế chứng minh tương đương ngôn ngữ tổng quát.

### 6.3. CYK và Parse Tree

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-14 | Chuỗi hợp lệ | Accepted | PASS |
| T22-15 | Chuỗi không hợp lệ | Rejected | PASS |
| T22-16 | Epsilon hợp lệ | Accepted | PASS |
| T22-17 | Epsilon không hợp lệ | Rejected | PASS |
| T22-18 | Terminal nhiều ký tự | Nhận dạng đúng id và num | PASS |
| T22-19 | Văn phạm mơ hồ | Dựng được cây hợp lệ | PASS |
| T22-20 | Terminal yield | Các lá khớp chuỗi đầu vào | PASS |
| T22-21 | Token ngoài bảng chữ cái | Rejected | PASS |

Kết quả: 8/8 PASS.

### 6.4. API Integration

| Mã ca | Mục tiêu | Kỳ vọng | Thực tế |
|---|---|---|---|
| T22-22 | API Parse | HTTP 200, success | PASS |
| T22-23 | API CNF | HTTP 200, is_cnf | PASS |
| T22-24 | API CYK | Accepted và có parse tree | PASS |
| T22-25 | Phục hồi sau request lỗi | Request tiếp theo thành công | PASS |

Kết quả: 4/4 PASS.

### 6.5. Tổng hợp Test Matrix

| Nhóm kiểm thử | Tổng | PASS | FAIL |
|---|---:|---:|---:|
| Parser | 5 | 5 | 0 |
| CNF | 8 | 8 | 0 |
| CYK và Parse Tree | 8 | 8 | 0 |
| API Integration | 4 | 4 | 0 |
| Tổng | 25 | 25 | 0 |

## 7. Kiểm thử Determinism và Mutation

### 7.1. Tính xác định của kết quả

Tính xác định yêu cầu cùng một dữ liệu đầu vào phải cho cùng một kết quả có cấu trúc qua nhiều lần thực thi.

Các dữ liệu được so sánh bao gồm:

- Grammar CNF đã chuẩn hóa.
- Kết quả nhận dạng của CYK.
- Bảng CYK, trace và backpointer.
- Cây phân tích được chọn.

Các thuộc tính biến động theo môi trường như thời gian thực thi không được sử dụng để so sánh tính xác định của thuật toán.

### 7.2. Kiểm thử giữa các tiến trình

T22-29 kiểm tra kết quả trên các tiến trình Python độc lập với năm giá trị `PYTHONHASHSEED`:

`0, 1, 42, 123, 999`

Năm kịch bản kiểm thử được thực hiện trên năm hash seed, tạo thành 25 tiến trình kiểm chứng.

Mục đích là phát hiện sự phụ thuộc vào thứ tự duyệt các cấu trúc dữ liệu như `set` và `dict`.

Các snapshot CNF, CYK và parse tree được chuyển thành dữ liệu JSON để đối chiếu.

### 7.3. Kiểm thử Mutation

T22-30 kiểm tra Grammar đầu vào và các Grammar trung gian qua các bước:

1. Remove epsilon productions.
2. Remove unit productions.
3. Remove useless symbols.
4. Replace terminals.
5. Binarization.
6. Validate CNF.
7. Run CYK.
8. Build parse tree.

Test lưu snapshot trước mỗi bước và kiểm tra dữ liệu trước đó không bị thay đổi.

Ngoài ra, test chủ động thay đổi Grammar kết quả để kiểm tra không có sự chia sẻ dữ liệu mutable gây ảnh hưởng đến Grammar ban đầu và các Grammar trung gian.

### 7.4. Kết quả kiểm thử

| Mã ca | Nội dung | Thực tế |
|---|---|---|
| T22-26 | CNF determinism | PASS |
| T22-27 | CYK determinism | PASS |
| T22-28 | Parse tree determinism | PASS |
| T22-29 | Cross-process determinism | PASS |
| T22-30 | Pipeline no mutation | PASS |

Kết quả: 5/5 PASS.

Thời gian chạy riêng: 26,34 giây.

25 tiến trình kiểm chứng hash seed là các lượt thực thi bên trong một ca Pytest, không được tính thành 25 ca kiểm thử độc lập.

## 8. Kiểm thử chức năng Test Runner

Test Runner được kiểm thử bằng 25 unit test nhằm xác minh tính chính xác của việc đọc dữ liệu, phân loại, xử lý lỗi và xuất báo cáo.

| Nhóm | Mã ca | Số test | PASS |
|---|---|---:|---:|
| Module classification | R01-R08 | 8 | 8 |
| JUnit XML parser | R09-R15 | 7 | 7 |
| Suite execution | R16-R19 | 4 | 4 |
| Environment và timeout | R20-R22 | 3 | 3 |
| Report generation | R23-R25 | 3 | 3 |
| Tổng | R01-R25 | 25 | 25 |

Các test bao phủ những trường hợp:

- Phân loại đúng module kiểm thử.
- Đọc trạng thái PASS, FAIL, ERROR và SKIP.
- Phát hiện XML không hợp lệ hoặc không chứa test.
- Phát hiện file báo cáo bị thiếu.
- Không báo PASS khi subprocess có exit code khác 0.
- Không báo PASS khi XML chứa test thất bại.
- Xử lý thiếu Node.js, thiếu executable và timeout.
- Lưu stdout, stderr khi xảy ra lỗi.
- Tổng hợp trạng thái thất bại từ các bộ kiểm thử.
- Xuất báo cáo JSON và Markdown.

Kết quả chạy riêng: 25/25 PASS trong 0,69 giây.

Các mã R01-R25 tại mục này là mã test nội bộ của Runner, không phải mã yêu cầu của bảng phân công dự án.

## 9. Kết quả kiểm thử tổng hợp

### 9.1. Môi trường thực thi

| Thành phần | Phiên bản |
|---|---|
| Hệ điều hành | Windows |
| Python | 3.11.9 |
| Pytest | 9.2.0 |
| Node.js | 24.20.0 |
| Flask | 3.1.3 |
| pytest-cov | 7.1.0 |
| Commit nền | 01fe99d |
| Nhánh | feature/T22-test-runner |

### 9.2. Kết quả trước và sau T22

| Giai đoạn | Python tests | JavaScript tests |
|---|---:|---:|
| Trước T22 | 816 | 26 |
| Sau Test Matrix | 841 | 26 |
| Sau Determinism và Mutation | 846 | 26 |
| Sau Unit Test Runner | 871 | 26 |

T22 bổ sung 55 ca kiểm thử Python, gồm 30 test nghiệp vụ và 25 unit test dành cho Runner.

### 9.3. Kết quả riêng của T22

| Bộ kiểm thử | Tổng | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| Test Matrix | 25 | 25 | 0 | 0 | 0 |
| Determinism và Mutation | 5 | 5 | 0 | 0 | 0 |
| Unit Test Runner | 25 | 25 | 0 | 0 | 0 |
| Tổng | 55 | 55 | 0 | 0 | 0 |

Tỷ lệ PASS: 100%.

Thời gian chạy toàn bộ test riêng T22: 23,25 giây.

### 9.4. Kết quả toàn dự án

| Module | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|
| Parser | 186 | 0 | 0 | 0 |
| CNF | 323 | 0 | 0 | 0 |
| CYK | 133 | 0 | 0 | 0 |
| Parse Tree | 46 | 0 | 0 | 0 |
| Integration | 72 | 0 | 0 | 0 |
| API / Application | 4 | 0 | 0 | 0 |
| UI / JavaScript | 78 | 0 | 0 | 0 |
| T22 Test Matrix | 25 | 0 | 0 | 0 |
| T22 Determinism / Mutation | 5 | 0 | 0 | 0 |
| T22 Runner | 25 | 0 | 0 | 0 |

Kết quả theo engine:

| Engine | Tổng | PASS | FAIL | ERROR | SKIP |
|---|---:|---:|---:|---:|---:|
| Python | 871 | 871 | 0 | 0 | 0 |
| JavaScript | 26 | 26 | 0 | 0 | 0 |

Thời gian Runner: 26,204 giây.

Final result: PASS.

Runner exit code: 0.

Số liệu được báo cáo riêng theo engine vì một số test Python gọi JavaScript tests bên trong. Không diễn giải tổng hai engine là số ca kiểm thử độc lập duy nhất.

## 10. Kiểm chứng Runner phát hiện lỗi

Một test thất bại có chủ đích được tạo tạm thời:

```python
def test_intentional_failure():
    assert False, "T22 intentional failure verification"
```

Runner được thực thi trên toàn bộ dự án để xác minh khả năng phát hiện lỗi thực tế.

| Tiêu chí | Kỳ vọng | Thực tế |
|---|---|---|
| Python PASS | 871 | 871 |
| Python FAIL | 1 | 1 |
| JavaScript PASS | 26 | 26 |
| Final result | FAIL | FAIL |
| Runner exit code | 1 | 1 |
| Hiển thị nguyên nhân lỗi | Có | Có |
| Xóa test tạm thời | Thành công | Thành công |

Thông báo lỗi ghi nhận:

```text
[FAIL] test_intentional_failure:
AssertionError: T22 intentional failure verification
```

Thời gian thực thi: 33,082 giây.

Kết luận: kiểm chứng đạt yêu cầu. Runner phát hiện đúng lỗi, không báo PASS sai và trả exit code khác 0.

Test lỗi được tạo có chủ đích để đánh giá Runner, không phải regression của thuật toán. File test tạm thời đã được xóa sau khi kiểm chứng.

## 11. Kiểm thử lặp lại

Runner được thực thi liên tiếp ba lần bằng lệnh:

```powershell
python scripts/run_tests.py --repeat 3 --output-dir reports/t22-repeat
```

| Lượt | Python PASS | JavaScript PASS | Thời gian | Kết quả |
|---|---:|---:|---:|---|
| Run 1 | 871/871 | 26/26 | 27,658s | PASS |
| Run 2 | 871/871 | 26/26 | 24,758s | PASS |
| Run 3 | 871/871 | 26/26 | 25,212s | PASS |

Tổng thời gian: 77,628 giây.

Thời gian trung bình: 25,876 giây.

Cả ba lượt đều không có FAIL, ERROR hoặc SKIP.

Báo cáo JSON của ba lượt được kiểm tra lại bằng script độc lập để xác nhận số lượng test và trạng thái từng engine.

Kết luận: kết quả bộ kiểm thử ổn định trong phạm vi ba lượt thực thi đã kiểm chứng.

## 12. Kiểm thử trên môi trường sạch

Một Python virtual environment mới được tạo trong thư mục tạm của hệ điều hành.

Quy trình:

1. Tạo virtual environment mới.
2. Cài dependencies từ `requirements.txt`.
3. Kiểm tra dependencies bằng `pip check`.
4. Chạy toàn bộ Test Runner bằng Python của môi trường mới.
5. Lưu báo cáo kết quả.
6. Xóa virtual environment tạm thời.

| Tiêu chí | Kết quả |
|---|---|
| Tạo virtual environment | PASS |
| Cài dependencies | PASS |
| pip check | No broken requirements found |
| Python tests | 871/871 PASS |
| JavaScript tests | 26/26 PASS |
| Runner exit code | 0 |
| Thời gian | 29,238 giây |

Kết quả chứng minh khả năng tái lập kiểm thử trên môi trường Python mới cài đặt.

Môi trường này vẫn sử dụng hệ điều hành Windows và Node.js hiện có trên máy, không tương đương với môi trường Docker hoàn toàn độc lập.

Máy local chưa có Docker CLI hoạt động. Kiểm chứng Runner T22 trong Docker và CI sau tích hợp chưa được xác nhận tại thời điểm lập tài liệu.

## 13. Hướng dẫn tái lập kiểm thử

### 13.1. Cài đặt môi trường

```powershell
python -m pip install -r requirements.txt
python -m pip check

python --version
node --version
```

Yêu cầu Python 3.11 và Node.js có hỗ trợ Node Test Runner cùng JUnit reporter. Môi trường local đã kiểm chứng sử dụng Node.js 24.20.0.

### 13.2. Chạy test riêng T22

```powershell
python -m pytest tests/test_t22_matrix.py -v

python -m pytest tests/test_t22_determinism.py -v

python -m pytest tests/test_t22_runner.py -v

python -m pytest tests/test_t22_matrix.py tests/test_t22_determinism.py tests/test_t22_runner.py -q
```

### 13.3. Chạy Test Runner tổng

```powershell
python scripts/run_tests.py
```

### 13.4. Các tham số hỗ trợ

| Lệnh | Chức năng |
|---|---|
| `python scripts/run_tests.py --help` | Hiển thị hướng dẫn |
| `python scripts/run_tests.py --repeat 3` | Thực thi ba lượt kiểm thử |
| `python scripts/run_tests.py --timeout 300` | Giới hạn timeout từng subprocess |
| `python scripts/run_tests.py --output-dir reports/custom` | Chọn thư mục báo cáo |

### 13.5. Tái lập kiểm chứng lỗi

Thực hiện trên PowerShell tại thư mục gốc repository:

```powershell
$failureTest = "tests/test_t22_temporary_failure.py"

if (Test-Path $failureTest) {
    throw "Temporary test already exists."
}

try {
    "def test_intentional_failure():`n    assert False, 'T22 intentional failure verification'" |
        Set-Content -Path $failureTest -Encoding UTF8

    python scripts/run_tests.py --output-dir reports/t22-failure

    $runnerExitCode = $LASTEXITCODE

    if ($runnerExitCode -ne 1) {
        throw "Unexpected exit code: $runnerExitCode"
    }

    Write-Host "Failure detection verified."
}
finally {
    Remove-Item -LiteralPath $failureTest -ErrorAction SilentlyContinue
}
```

### 13.6. Tái lập môi trường Python sạch

```powershell
$cleanEnv = Join-Path $env:TEMP ("T22-clean-" + [guid]::NewGuid().ToString("N"))

python -m venv $cleanEnv
$cleanPython = Join-Path $cleanEnv "Scripts\python.exe"

try {
    & $cleanPython -m pip install -r requirements.txt

    if ($LASTEXITCODE -ne 0) {
        throw "Dependency installation failed."
    }

    & $cleanPython -m pip check

    if ($LASTEXITCODE -ne 0) {
        throw "Dependency check failed."
    }

    & $cleanPython scripts/run_tests.py --output-dir reports/t22-clean

    if ($LASTEXITCODE -ne 0) {
        throw "Clean environment tests failed."
    }
}
finally {
    Remove-Item -LiteralPath $cleanEnv -Recurse -Force
}
```

### 13.7. Báo cáo đầu ra

Mỗi lần chạy tạo một thư mục có mã định danh riêng, gồm:

- `test-report.json`: dữ liệu chi tiết từng ca kiểm thử.
- `test-report.md`: báo cáo tổng hợp.
- `python.junit.xml`: kết quả Pytest.
- Các file JUnit XML của JavaScript tests.
- Các file stdout và stderr tương ứng.

Thư mục `reports/` được loại trừ khỏi Git bằng `.gitignore`.

Các báo cáo được chọn để bàn giao được lưu riêng trong thư mục minh chứng T22.

## 14. Minh chứng kiểm thử

Các ảnh dưới đây được hiển thị lại từ báo cáo JSON của những lần kiểm thử thực tế, không phải ảnh chạy Pytest trực tiếp tại thời điểm chụp. Mỗi ảnh ghi rõ nguồn báo cáo và chế độ `Recorded test report`.

### 14.1. Test Matrix

![Test Matrix 25 passed](../contributions/TV5/evidence/T22/01-t22-matrix-25-passed.png)

### 14.2. Determinism và Mutation

![Determinism and Mutation 5 passed](../contributions/TV5/evidence/T22/02-t22-determinism-5-passed.png)

### 14.3. Unit Test Runner

![Runner unit tests 25 passed](../contributions/TV5/evidence/T22/03-t22-runner-25-passed.png)

### 14.4. Toàn bộ kiểm thử T22

![All T22 tests 55 passed](../contributions/TV5/evidence/T22/04-t22-all-55-passed.png)

### 14.5. Test Runner toàn dự án

![Full project test runner passed](../contributions/TV5/evidence/T22/05-full-runner-passed.png)

### 14.6. Kiểm chứng lỗi có chủ đích

![Intentional failure detected](../contributions/TV5/evidence/T22/06-runner-failure-detected.png)

### 14.7. Kiểm thử lặp lại ba lần

![Repeated execution passed](../contributions/TV5/evidence/T22/07-runner-repeat-3-passed.png)

### 14.8. Kiểm thử môi trường sạch

![Clean Python environment passed](../contributions/TV5/evidence/T22/08-clean-environment-passed.png)

### 14.9. Báo cáo chi tiết

| Nội dung | JSON | Markdown |
|---|---|---|
| Runner toàn dự án | [JSON](../contributions/TV5/evidence/T22/full-run.json) | [Markdown](../contributions/TV5/evidence/T22/full-run.md) |
| Kiểm chứng lỗi | [JSON](../contributions/TV5/evidence/T22/failure-run.json) | [Markdown](../contributions/TV5/evidence/T22/failure-run.md) |
| Kiểm thử lặp lại | [JSON](../contributions/TV5/evidence/T22/repeat-run.json) | [Markdown](../contributions/TV5/evidence/T22/repeat-run.md) |
| Môi trường sạch | [JSON](../contributions/TV5/evidence/T22/clean-run.json) | [Markdown](../contributions/TV5/evidence/T22/clean-run.md) |

Các báo cáo trên được tạo khi mã nguồn T22 còn trong working tree local, trên commit nền 01fe99d. Vì vậy commit được ghi trong báo cáo không phải commit bàn giao cuối cùng của T22.

Các đường dẫn tuyệt đối trong báo cáo phản ánh môi trường lúc thực thi. Lệnh tái lập cần được chạy tại repository của người kiểm thử.

## 15. Đánh giá yêu cầu T22 và R21

| Yêu cầu | Kết quả | Trạng thái |
|---|---|---|
| Gom bộ kiểm thử của dự án | Runner Python và JavaScript | Đạt |
| Chuẩn hóa fixture | JSON và mã ca cố định | Đạt |
| Tối thiểu 18 ca kiểm thử | 30 test nghiệp vụ | Đạt |
| Determinism CNF | T22-26 PASS | Đạt |
| Determinism CYK | T22-27 PASS | Đạt |
| Determinism Parse Tree | T22-28 PASS | Đạt |
| Cross-process determinism | T22-29 PASS | Đạt |
| Không mutation Grammar | T22-30 PASS | Đạt |
| Kiểm thử Runner | 25/25 PASS | Đạt |
| Xuất báo cáo Pass/Fail | JSON, Markdown, XML, log | Đạt |
| Phát hiện lỗi thực tế | Exit code 1 khi có test lỗi | Đạt |
| Kiểm thử lặp lại | 3/3 lượt PASS | Đạt |
| Môi trường Python sạch | Toàn bộ test PASS | Đạt |
| Minh chứng kiểm thử | 8 ảnh và 8 báo cáo | Đạt |
| Kiểm thử Docker T22 | Chưa xác nhận | Chờ kiểm chứng |
| Kiểm thử CI sau tích hợp | Chưa xác nhận | Chờ kiểm chứng |

Không phát hiện regression trong các lần kiểm thử thông thường của T22. Lỗi có chủ đích được sử dụng riêng để kiểm chứng cơ chế báo lỗi của Runner và đã được xóa.

## 16. Hạn chế và hướng phát triển

- Kiểm thử trên tập hữu hạn dữ liệu không chứng minh tính đúng đắn cho mọi CFG.
- Tính xác định được kiểm chứng trong phạm vi các văn phạm, chuỗi và hash seed đã chọn.
- Thời gian thực thi phụ thuộc vào cấu hình máy, hệ điều hành và phiên bản runtime.
- Phân loại module hiện dựa trên quy ước đặt tên file kiểm thử.
- Một số Python tests gọi JavaScript tests nội bộ nên cần phân biệt số lượt thực thi và số ca kiểm thử duy nhất.
- Runner thực thi theo thứ tự tuần tự, chưa tối ưu chạy song song.
- Báo cáo hiện lưu đường dẫn môi trường thực thi; chưa hỗ trợ đóng gói toàn bộ log bằng đường dẫn tương đối.
- Kiểm thử môi trường sạch local chỉ xác minh Python virtual environment.
- Chưa xác nhận Runner T22 trên Docker và môi trường CI Node.js 22.
- Không thay thế kiểm thử giao diện trực quan bằng trình duyệt hoặc kiểm thử hiệu năng chuyên sâu.

## 17. Checklist bàn giao

- [x] Đồng bộ nhánh develop.
- [x] Tạo nhánh feature/T22-test-runner.
- [x] Kiểm thử nền 816 Python và 26 JavaScript.
- [x] Xây dựng JSON fixture.
- [x] Hoàn thành 25 test Matrix.
- [x] Hoàn thành 5 test determinism và mutation.
- [x] Xây dựng Test Runner tổng.
- [x] Hoàn thành 25 unit test Runner.
- [x] Kiểm thử riêng T22 đạt 55/55 PASS.
- [x] Kiểm thử toàn dự án đạt 871 Python và 26 JavaScript PASS.
- [x] Kiểm chứng Runner phát hiện lỗi có chủ đích.
- [x] Kiểm thử Runner lặp lại ba lần.
- [x] Kiểm thử môi trường Python sạch.
- [x] Xuất báo cáo JSON, Markdown, JUnit XML và log.
- [x] Bổ sung tám ảnh và tám báo cáo minh chứng.
- [x] Kiểm tra 16/16 file minh chứng.
- [x] Loại trừ thư mục reports khỏi Git.
- [x] Hoàn thiện nội dung tài liệu bàn giao.
- [ ] Kiểm chứng Runner trong Docker.
- [ ] Commit và push.
- [ ] Tạo Pull Request.
- [ ] GitHub Actions PASS.
- [ ] Leader review và approve.
- [ ] Merge vào develop.
- [ ] Cập nhật Sheet tiến độ.

## 18. Tài liệu tham khảo

1. Pytest Documentation: https://docs.pytest.org/
2. Pytest Parametrization: https://docs.pytest.org/en/stable/how-to/parametrize.html
3. Node.js Test Runner: https://nodejs.org/api/test.html
4. Python Subprocess: https://docs.python.org/3/library/subprocess.html
5. Python ElementTree: https://docs.python.org/3/library/xml.etree.elementtree.html
6. Python Virtual Environments: https://docs.python.org/3/library/venv.html
7. Python PYTHONHASHSEED: https://docs.python.org/3/using/cmdline.html
8. Mã nguồn và tài liệu các module Parser, CNF, CYK, Parse Tree và Integration của dự án.

Công cụ AI được sử dụng để hỗ trợ xây dựng mã kiểm thử, rà soát cấu trúc Runner và biên tập tài liệu. Kết quả kiểm thử và minh chứng được lấy từ các lần thực thi thực tế trên máy của thành viên phụ trách.

## 19. Kết luận

T22 đã xây dựng thành công Test Matrix và Test Runner tổng cho hệ thống CFG-CNF-CYK Visualizer.

Kết quả đóng góp gồm 30 ca kiểm thử nghiệp vụ và 25 unit test Runner, nâng tổng số Python tests từ 816 lên 871. Toàn bộ 871 Python tests và 26 JavaScript tests đều PASS trong các lần kiểm thử thông thường đã thực hiện.

Các kiểm thử determinism và mutation xác nhận tính nhất quán của CNF, CYK và cây phân tích được chọn trong phạm vi dữ liệu kiểm chứng, đồng thời xác nhận Grammar ban đầu và các Grammar trung gian không bị thay đổi ngoài ý muốn.

Runner đã được kiểm chứng khả năng phát hiện lỗi, thực thi lặp lại và tái lập trên môi trường Python sạch. Hệ thống báo cáo hỗ trợ truy xuất kết quả, thời gian và lỗi của từng ca kiểm thử.

Phần triển khai và kiểm thử local đã hoàn thành. Việc xác nhận Docker, CI, review và merge được thực hiện trong giai đoạn bàn giao và tích hợp cuối cùng.


<a id="source-25"></a>

## Nguồn 25 - T23 - TV3

- Tài liệu gốc: [T23-thuc-nghiem.md](../contributions/TV3/T23-thuc-nghiem.md).
- Phiên bản GitHub: [Commit cố định](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/blob/e459737e98a81fdeec63182ded35cda5221d2d09/docs/contributions/TV3/T23-thuc-nghiem.md).
- Nhánh chính: `feature/T23-thuc-nghiem`.
- PR liên quan: [#44](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/44), [#45](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/45).
- Số dòng nguồn: 210.

# T23 - Thực Nghiệm Đo Số Luật, Thời Gian, Bộ Nhớ, Đối Chứng JFLAP & Tổng Hợp Kiểm Thử

## 1. Thông tin task

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T23 |
| Người thực hiện | Thành Viên 3 - Đức Tiến |
| Hạng mục | Thực nghiệm & Đánh giá |
| Nhánh GitHub | `feature/T23-thuc-nghiem` |
| Script tái lập | [`scripts/benchmark_t23.py`](../../scripts/benchmark_t23.py) |
| Dữ liệu gốc & Biểu đồ | [`evidence/T23/t23_raw_data.json`](../contributions/TV3/evidence/T23/t23_raw_data.json), [`t23_cnf_results.csv`](../contributions/TV3/evidence/T23/t23_cnf_results.csv), [`t23_cyk_results.csv`](../contributions/TV3/evidence/T23/t23_cyk_results.csv), 3 biểu đồ `.svg` |
| Trạng thái | Hoàn thành (100%) |

---

## 2. Cấu hình môi trường & Phương pháp đo

Toàn bộ số liệu trong báo cáo được sinh trực tiếp từ lệnh:
```powershell
.\.venv\Scripts\python.exe scripts/benchmark_t23.py
```

| Thông số môi trường | Giá trị thực tế |
|---|---|
| Hệ điều hành | `Windows-11-10.0.26300-SP0` |
| CPU | `16` luồng logic (x86_64) |
| RAM vật lý | `7.77 GB` |
| Python | `CPython 3.12.10` (`.venv`) |
| Java (đối chứng JFLAP) | `OpenJDK 17.0.17 (Temurin-17.0.17+10)` |
| Đồng hồ đo thời gian | `time.perf_counter()` (đơn vị `ms`) |
| Đo đỉnh bộ nhớ | `tracemalloc.get_traced_memory()` — chỉ đo đỉnh cấp phát bộ nhớ đối tượng Python trong khối đo (đơn vị `KB`), không phải tổng RAM của tiến trình OS hay container |
| Phương pháp giảm nhiễu | Chuyển đổi CNF: `warmup = 3`, lặp `runs = 15` (lấy `median`, kèm `min`/`max`/`stdev`); CYK: `warmup = 2`, lặp `runs = 9` |

---

## 3. Thực nghiệm 1: Chuyển đổi CFG $\to$ CNF (Số luật, Thời gian, Bộ nhớ)

### 3.1. Bảng số liệu đo trên 6 văn phạm đại diện

| Mã | Văn phạm CFG | `\|V\|` trước $\to$ sau | `\|P\|` trước $\to$ sau | Hệ số phình luật | Start sau CNF | Đạt `validateCNF` | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---|---|---:|---:|---:|:---:|:---:|---:|---:|
| `G1` | `S -> a S b \| a b` | `1 → 4` | `2 → 5` | `×2.50` | `S` | Có | `0.2113` | `17.40` |
| `G2` | `S -> a S b \| ε` (Hopcroft `S0`) | `1 → 6` | `2 → 9` | `×4.50` | `S0` | Có | `0.3123` | `29.09` |
| `G3` | Tổng hợp 5 bước (`ε` + unit + useless + dài) | `5 → 5` | `8 → 8` | `×1.00` | `S` | Có | `0.3939` | `33.01` |
| `G4` | Biểu thức số học (`+`, `*`, `()`, `id`, `num`) | `3 → 13` | `7 → 22` | `×3.14` | `E` | Có | `0.5208` | `57.06` |
| `G5` | Ngoặc cân bằng Dyck mơ hồ (`(S) \| SS \| ε`) | `1 → 6` | `3 → 11` | `×3.67` | `S0` | Có | `0.3562` | `33.68` |
| `G6` | Bùng nổ `ε` (4 biến nullable: `S -> ABCD \| x`) | `5 → 11` | `10 → 27` | `×2.70` | `S` | Có | `0.6713` | `71.27` |

![So sánh số luật sinh trước và sau chuẩn hóa CNF](../contributions/TV3/evidence/T23/01-cnf-rule-growth.svg)

### 3.2. Nhận xét về chuyển đổi CNF
- Tất cả 6/6 văn phạm đều chuyển đổi trong dưới `0.70 ms`, đỉnh cấp phát bộ nhớ Python theo `tracemalloc` `< 72 KB` và vượt qua 100% `validateCNF`.
- Hệ số phình số luật phổ biến nằm trong khoảng **2.5× đến 4.5×** do 2 nguyên nhân chính: (i) thêm biến trung gian cho terminal và nhị phân hóa luật dài (`G1`, `G4`), và (ii) khử tổ hợp biến nullable (`G2`, `G5`, `G6`, trong đó một luật có $k$ biến nullable sinh tối đa $2^k - 1$ biến thể).
- Riêng `G3` có hệ số `×1.00` vì bước loại bỏ ký hiệu vô ích (`U -> z`) và unit production bù trừ phần luật mới sinh khi nhị phân hóa.

---

## 4. Thực nghiệm 2: Hiệu năng CYK theo độ dài chuỗi $n$ & So sánh lý thuyết

### 4.1. Bảng số liệu CYK chi tiết

#### A. Văn phạm không mơ hồ `a^k b^k` CNF (`5` luật, Accepted)

| $n$ | Số ô DP $\frac{n(n+1)}{2}$ | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `6` | `21` | `12` | `11` | `0.0805` | `9.77` |
| `10` | `55` | `24` | `19` | `0.1960` | `18.45` |
| `16` | `136` | `42` | `31` | `0.5732` | `38.82` |
| `20` | `210` | `54` | `39` | `1.0116` | `56.62` |
| `30` | `465` | `84` | `59` | `3.2626` | `118.16` |
| `40` | `820` | `114` | `79` | `7.3842` | `201.26` |
| `50` | `1275` | `144` | `99` | `14.2641` | `308.91` |
| `60` | `1830` | `174` | `119` | `24.2858` | `436.05` |

#### B. Biểu thức số học CNF (`22` luật, Accepted)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `5` | `15` | `32` | `19` | `0.1262` | `12.02` |
| `11` | `66` | `121` | `49` | `0.3837` | `30.03` |
| `19` | `190` | `301` | `105` | `1.2666` | `72.00` |
| `29` | `435` | `632` | `199` | `3.9727` | `152.71` |
| `39` | `780` | `1031` | `315` | `7.9247` | `255.23` |
| `49` | `1225` | `1572` | `459` | `14.3038` | `395.56` |
| `59` | `1770` | `2161` | `625` | `26.7876` | `553.41` |

#### C. Văn phạm mơ hồ dày `S -> S S | a` (`2` luật, Accepted)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `5` | `15` | `20` | `25` | `0.0967` | `9.58` |
| `10` | `55` | `165` | `175` | `0.6340` | `42.92` |
| `15` | `120` | `560` | `575` | `2.2211` | `123.75` |
| `20` | `210` | `1330` | `1350` | `5.7563` | `270.39` |
| `25` | `325` | `2600` | `2625` | `13.3543` | `527.38` |
| `30` | `465` | `4495` | `4525` | `22.6939` | `964.23` |
| `40` | `820` | `10660` | `10700` | `60.0499` | `2342.79` |
| `50` | `1275` | `20825` | `20875` | `143.3294` | `4548.00` |

#### D. Chuỗi bị từ chối do sai cấu trúc `a^(k+1) b^(k-1)` (`5` luật, Rejected)

| $n$ | Số ô DP | Phép kết hợp | Số trace | Median (ms) | Đỉnh bộ nhớ Python (`tracemalloc`, KB) |
|---:|---:|---:|---:|---:|---:|
| `10` | `55` | `21` | `17` | `0.1886` | `18.16` |
| `20` | `210` | `51` | `37` | `0.9915` | `56.38` |
| `30` | `465` | `81` | `57` | `3.2867` | `117.87` |
| `40` | `820` | `111` | `77` | `7.3898` | `200.97` |
| `50` | `1275` | `141` | `97` | `14.6213` | `308.62` |
| `60` | `1830` | `171` | `117` | `25.2950` | `435.76` |

### 4.2. Biểu đồ thời gian và đỉnh bộ nhớ

![Thời gian thực thi CYK theo độ dài chuỗi n](../contributions/TV3/evidence/T23/02-cyk-time-vs-n.svg)

![Đỉnh bộ nhớ CYK theo độ dài chuỗi n](../contributions/TV3/evidence/T23/03-cyk-memory-vs-n.svg)

### 4.3. Đối chiếu tỷ lệ tăng trưởng thực nghiệm với độ phức tạp lý thuyết $O(n^3)$

| Kịch bản | Cặp $(n_1 \to n_2)$ | Tỷ lệ thực nghiệm $T(n_2)/T(n_1)$ | Tỷ lệ lý thuyết $(n_2/n_1)^3$ | Nhận xét |
|---|---:|---:|---:|---|
| `a^k b^k` (không mơ hồ) | `30 → 60` | `7.44×` | `8.00×` | Khớp sát bậc $O(n^3)$ (bảng DP thưa, vòng lặp ngoài `length/start/split` chi phối) |
| Biểu thức số học (22 luật) | `29 → 59` | `6.74×` | `8.42×` | Nhờ chỉ mục `CNFRuleIndex` tra cứu $O(1)$, thời gian gần tương đương `a^k b^k` dù số luật gấp 4.4× |
| Rejected sai cấu trúc | `30 → 60` | `7.70×` | `8.00×` | CYK vẫn duyệt đủ toàn bảng tam giác trước khi kết luận `Rejected` |
| **Mơ hồ dày `S -> SS \| a`** | **`25 → 50`** | **`10.73×`** | **`8.00×`** | **Tỷ lệ tăng thời gian quan sát được cao hơn đường chuẩn $O(n^3)$.** Kết quả này chưa đủ để khẳng định bậc tiệm cận từ một cặp điểm đo đơn lẻ, nhưng nhất quán với nút thắt cổ chai ở bước khử trùng trace (Mục 5) |

---

## 5. Phân tích Bottleneck, Giới hạn & Rủi ro Input Lớn

1. **Bottleneck số 1 — Lưu và khử trùng trace trong văn phạm mơ hồ dày (Phát hiện thực nghiệm quan trọng):**
   - Tại $n = 50$, `S -> S S | a` chỉ có `2` luật nhưng chậm hơn `a^k b^k` (`5` luật) tới **10.0×** (`143.33 ms` so với `14.26 ms`) và đỉnh cấp phát bộ nhớ Python theo `tracemalloc` cao gấp **14.7×** (`4,548 KB` với `20,875` đối tượng `CYKTraceEntry` so với `309 KB` với `99` trace).
   - Nguyên nhân trực tiếp tại `app/algorithms/cyk/core.py` (dòng 126): `if entry not in entries: entries.append(entry)` thực hiện tìm kiếm tuyến tính $O(\ell)$ trên danh sách `list` cho mỗi ô có tối đa $\ell - 1$ điểm chia, làm chi phí khử trùng lý thuyết trên grammar mơ hồ dày có thể lên đến $O(n^4)$ và bộ nhớ lưu trace đạt $O(n^3)$ thay vì $O(n^2)$.
   - *Hướng tối ưu tương lai:* Dùng `set` song song hoặc lưu `dict` theo khóa `(split, left_var, right_var)` để đưa khử trùng về $O(1)$.
2. **Bottleneck số 2 — Bùng nổ tổ hợp ở bước khử $\varepsilon$-production:**
   - Một luật có $k$ biến nullable liên tiếp sinh tối đa $2^k - 1$ biến thể (hàm mũ $O(2^k)$). Hệ thống hiện đã đặt rào chắn an toàn web ở T21A (`ngân sách 4.096 tổ hợp epsilon ước lượng`, `tối đa 2.000 luật/bước CNF`).
3. **Giới hạn cú pháp & trình diễn web:**
   - Parser chỉ hỗ trợ biến bắt đầu bằng chữ in hoa, từ khóa đa ký tự chuẩn (`id`, `num`) và bộ toán tử cơ bản (`+`, `-`, `*`, `/`, `(`, `)`).
   - Với grammar mơ hồ, giao diện chỉ hiển thị **1 cây phân tích cú pháp đại diện** (kèm thông báo tổng số cây dẫn xuất bị chặn trần ở `1.000` trong `explanation.py` để tránh tràn số Catalan).
   - Rào chắn web (T21A): tối đa **`60` token** cho CYK và `n³ × |P_CNF| ≤ 5.000.000` để bảo đảm trình duyệt không bị đơ khi render bảng tam giác $\frac{60 \times 61}{2} = 1.830$ ô.

---

## 6. Đối chứng JFLAP 7.1 trên 2 CFG đại diện

### 6.1. CFG 1 — `S -> a S b | a b` (File JFLAP: `docs/contributions/TV1/evidence/T15/jflap/t15-source.jff`)
- **So sánh CNF:**
  - Ứng dụng: `4` biến (`S, B1, T_A, T_B`), `5` luật (`S -> T_A B1 | T_A T_B`, `B1 -> S T_B`, `T_A -> a`, `T_B -> b`).
  - JFLAP 7.1: `4` biến (`S, D(1), B(a), B(b)`), `5` luật (`S -> B(a) D(1) | B(a) B(b)`, `D(1) -> S B(b)`, `B(a) -> a`, `B(b) -> b`).
  - **Kết luận CNF:** Đẳng cấu 1–1 hoàn toàn; chỉ khác quy ước đặt tên biến phụ (`T_A/B1` vs `B(a)/D(1)`).
- **Đối chứng 10 chuỗi Accepted / Rejected + Parse Tree:**

| STT | Chuỗi $w$ | JFLAP 7.1 | Ứng dụng (CYK) | Khớp | Parse Tree Yield |
|---:|---|:---:|:---:|:---:|---|
| 1 | `ab` | Accepted | Accepted | Khớp | `ab` |
| 2 | `aabb` | Accepted | Accepted | Khớp | `aabb` |
| 3 | `aaabbb` | Accepted | Accepted | Khớp | `aaabbb` |
| 4 | `aaaabbbb` | Accepted | Accepted | Khớp | `aaaabbbb` |
| 5 | `ε` | Rejected | Rejected | Khớp | — |
| 6 | `a` | Rejected | Rejected | Khớp | — |
| 7 | `aab` | Rejected | Rejected | Khớp | — |
| 8 | `abb` | Rejected | Rejected | Khớp | — |
| 9 | `abab` | Rejected | Rejected | Khớp | — |
| 10 | `ba` | Rejected | Rejected | Khớp | — |

### 6.2. CFG 2 — CYK kinh điển (`S -> AB | BC; A -> BA | a; B -> CC | b; C -> AB | a`, File JFLAP: `docs/contributions/TV2/evidence/T16/jflap/t16-cyk-classic.jff`)
- **So sánh CNF:** Văn phạm đã ở sẵn dạng chuẩn CNF (`4` biến, `8` luật); cả JFLAP và ứng dụng đều giữ nguyên 100%.
- **Đối chứng 10 chuỗi Accepted / Rejected + Parse Tree:**

| STT | Chuỗi $w$ | JFLAP 7.1 | Ứng dụng (CYK) | Khớp | Parse Tree Yield |
|---:|---|:---:|:---:|:---:|---|
| 1 | `baaba` | Accepted | Accepted | Khớp | `baaba` |
| 2 | `bab` | Accepted | Accepted | Khớp | `bab` |
| 3 | `ab` | Accepted | Accepted | Khớp | `ab` |
| 4 | `ba` | Accepted | Accepted | Khớp | `ba` |
| 5 | `bbab` | Accepted | Accepted | Khớp | `bbab` |
| 6 | `a` | Rejected | Rejected | Khớp | — |
| 7 | `b` | Rejected | Rejected | Khớp | — |
| 8 | `aba` | Rejected | Rejected | Khớp | — |
| 9 | `baba` | Rejected | Rejected | Khớp | — |
| 10 | `bbbbb` | Rejected | Rejected | Khớp | — |

- **Bổ sung đối chứng JFLAP headless thực thi trực tiếp bằng Java (T21 — `S -> a S b | ε`):** File [`docs/contributions/TV4/evidence/T21/jflap/verification.json`](../contributions/TV4/evidence/T21/jflap/verification.json) xác nhận chạy trực tiếp `JFLAP7.1.jar` BruteParser khớp `3/3` chuỗi (`aabb` Accepted, `aab` Rejected, `ε` Accepted).
- **Kết luận đối chứng JFLAP:** Ứng dụng khớp **20/20** kết quả tham chiếu được kiểm tra trên 2 tệp grammar JFLAP (`t15-source.jff`, `t16-cyk-classic.jff`), khớp cấu trúc CNF đẳng cấu 1–1 với ảnh/kết quả JFLAP 7.1 của T15 và mọi chuỗi `Accepted` đều dựng được Parse Tree có `terminal_yield()` trùng khít chuỗi gốc; ngoài ra, **3/3** trường hợp của T21 đã được chạy xác thực trực tiếp bằng JFLAP 7.1 ở chế độ headless. *(Lưu ý: `scripts/benchmark_t23.py` kiểm tra tự động 20 chuỗi theo bảng tham chiếu đã ghi sẵn, không trực tiếp gọi `JFLAP.jar` trong lúc chạy benchmark).*

---

## 7. Tổng hợp dữ liệu kiểm thử từ các task kiểm thử (T05, T09, T15, T16, T21, T22)

> **Phân biệt nguồn số liệu:** Các số liệu benchmark CNF/CYK (Mục 3–4) được đo trực tiếp bằng `scripts/benchmark_t23.py` trên máy thực nghiệm; các số liệu kiểm thử membership CFG vs CNF, idempotence, validator và test runner dưới đây được **tổng hợp nguyên trạng** từ báo cáo bàn giao của các task kiểm thử (T05, T09, T15, T16, T21, T22), không yêu cầu các thành viên chạy lại.

| Hạng mục kiểm chứng | Nguồn dữ liệu | Quy mô kiểm thử | Kết quả tổng hợp |
|---|---|---|---|
| **Parser & Khử $\varepsilon$** | `T05` (`TV2`) | `80` test (`test_parser_epsilon.py`) + `52` test (`test_remove_epsilon.py`) | **100% PASS** |
| **CNF Validator (9 mã vi phạm Hopcroft)** | `T09` (`TV2`) | `53` test (`test_validate_cnf.py`) | **53/53 PASS (100%)** |
| **Pipeline CFG $\to$ CNF & Idempotence** | `T15` (`TV1`) | `28` test tích hợp (`test_cnf_pipeline_integration.py`), chạy lặp lần 2 trên output CNF + kiểm tra mọi chuỗi $\{a,b\}$ độ dài `0..6` | **28/28 PASS (100%)** |
| **Membership trước/sau CNF (CFG vs CNF)** | `T16` (`TV2`) | Earley oracle độc lập so sánh `75` cặp chuỗi trên `8` CFG + vét cạn **`381` phép so sánh 3 chiều** (toán học – Earley CFG – CYK CNF) độ dài `0..6` | **75/75 (100%)** & **381/381 (100%)** |
| **Tích hợp toàn luồng, Docker & CI** | `T21A/B` (`TV4`, `TV1`) | `44` test tích hợp API + `8` test JS request/timeout + Docker healthy + GitHub Actions CI | **100% PASS** |
| **Unified Test Runner & Determinism** | `T22` (`TV5`) | `25` ca test matrix + `5` ca determinism/immutability + `25` ca runner (`repeat=3`, clean venv) | **871/871 Python + 26/26 JS PASS (100%)** |

---

## 8. Kết luận & Bàn giao cho T24

- **Nguồn số liệu rõ ràng:** Các số liệu benchmark CNF/CYK (Mục 3–4) được tạo trực tiếp bởi `scripts/benchmark_t23.py`; số liệu kiểm thử membership, idempotence, validator và runner (Mục 7) được tổng hợp từ các task kiểm thử T05–T22; phần đối chứng JFLAP gồm 20 chuỗi tham chiếu trên 2 tệp `.jff` kết hợp với 3 chuỗi đã chạy JFLAP 7.1 headless ở T21.
- Đã hoàn tất đầy đủ 7 mục checklist của T23 kèm bộ kiểm thử tự động cho chính script thực nghiệm tại [`tests/test_t23_benchmark.py`](../../tests/test_t23_benchmark.py).
- Toàn bộ dữ liệu gốc (`.json`, `.csv`), biểu đồ (`.svg`) và script tái lập (`scripts/benchmark_t23.py`) đã được lưu trữ đầy đủ để **T24** kiểm tra minh chứng cá nhân của 5 thành viên và đưa vào báo cáo cuối kỳ.

### Ảnh minh chứng chạy thực nghiệm
![Chạy script thực nghiệm benchmark_t23.py](../contributions/TV3/evidence/T23/04-benchmark-run.png)


## Tài liệu và minh chứng bổ trợ

- [README của dự án](../../README.md).
- [T22 - Báo cáo kiểm thử tổng](../contributions/TV5/evidence/T22/).
- [T23 - Dữ liệu thực nghiệm](../contributions/TV3/evidence/T23/).
- [T24 - Đối chứng JFLAP của TV5](../contributions/TV5/evidence/T24/jflap-verification.md).

Các tài liệu bổ trợ được liên kết thay vì sao chép lại toàn bộ để tránh nhân bản báo cáo và minh chứng.
