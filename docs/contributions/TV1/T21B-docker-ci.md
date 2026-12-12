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

Minh chứng: [01-docker-build-success.png](evidence/T21B/01-docker-build-success.png)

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

Minh chứng: [02-container-healthy.png](evidence/T21B/02-container-healthy.png)

### 4.3. Kiểm tra health API

```powershell
Invoke-RestMethod http://127.0.0.1:5000/health
```

Kết quả API:

```text
service                 status
cfg-cnf-cyk-visualizer  healthy
```

Minh chứng: [03-health-api.png](evidence/T21B/03-health-api.png)

## 5. Kiểm chứng chức năng trong container

Văn phạm sử dụng:

```text
S -> a S b | ε
```

### 5.1. Chuỗi được chấp nhận

Với chuỗi `aabb`, hệ thống chuyển văn phạm sang CNF, CYK trả về `Accepted`, đồng thời giao diện hiển thị bảng CYK và cây dẫn xuất. Kết quả tại ô đích chứa ký hiệu bắt đầu sau chuẩn hóa.

Minh chứng: [04-docker-accepted-recovery.png](evidence/T21B/04-docker-accepted-recovery.png)

### 5.2. Chuỗi bị từ chối

Với chuỗi `aab`, CYK trả về `Rejected`. Ô đích của bảng CYK là tập rỗng, trong khi các bước xét và điểm chia vẫn được hiển thị đầy đủ.

Minh chứng kết luận: [05-docker-rejected-result.png](evidence/T21B/05-docker-rejected-result.png)

Minh chứng bảng CYK: [05-docker-rejected-table.png](evidence/T21B/05-docker-rejected-table.png)

### 5.3. Dữ liệu văn phạm không hợp lệ

Dữ liệu thử:

```text
S a S b
```

Hệ thống không chạy thuật toán với dữ liệu sai, thông báo đúng vị trí lỗi tại dòng 1, cột 1, phân loại lỗi là `Thiếu mũi tên` và đưa ra gợi ý cú pháp hợp lệ.

Minh chứng: [06-docker-grammar-error.png](evidence/T21B/06-docker-grammar-error.png)

### 5.4. Phục hồi sau lỗi

Sau khi sửa văn phạm về dạng hợp lệ và chạy lại chuỗi `aabb`, hệ thống tiếp tục trả về `Accepted` mà không cần tải lại trang. Điều này xác nhận lỗi đầu vào không làm giao diện bị khóa hoặc làm hỏng trạng thái của lần chạy tiếp theo.

Minh chứng: [04-docker-accepted-recovery.png](evidence/T21B/04-docker-accepted-recovery.png)

## 6. Kết quả kiểm thử

### 6.1. Kiểm thử Python

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Kết quả: `816 passed in 2.86s`.

Minh chứng: [07-python-816-passed.png](evidence/T21B/07-python-816-passed.png)

### 6.2. Kiểm thử JavaScript

```powershell
node --test tests/*.cjs
```

Kết quả: `26` kiểm thử đạt, `0` kiểm thử thất bại.

Minh chứng: [08-node-26-passed.png](evidence/T21B/08-node-26-passed.png)

## 7. Cập nhật CI

Workflow `.github/workflows/ci.yml` được bổ sung:

1. Cài đặt Node.js 22 bằng `actions/setup-node@v4`.
2. Chạy kiểm thử JavaScript bằng `node --test tests/*.cjs`.
3. Chạy kiểm thử Python bằng `python -m pytest -v`.
4. Giữ job `docker-build` để xác nhận Docker image build được trên môi trường CI.

Minh chứng thay đổi cấu hình: [09-ci-node-setup-diff.png](evidence/T21B/09-ci-node-setup-diff.png)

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
