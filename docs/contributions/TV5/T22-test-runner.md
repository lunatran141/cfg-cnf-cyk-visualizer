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

![Test Matrix 25 passed](evidence/T22/01-t22-matrix-25-passed.png)

### 14.2. Determinism và Mutation

![Determinism and Mutation 5 passed](evidence/T22/02-t22-determinism-5-passed.png)

### 14.3. Unit Test Runner

![Runner unit tests 25 passed](evidence/T22/03-t22-runner-25-passed.png)

### 14.4. Toàn bộ kiểm thử T22

![All T22 tests 55 passed](evidence/T22/04-t22-all-55-passed.png)

### 14.5. Test Runner toàn dự án

![Full project test runner passed](evidence/T22/05-full-runner-passed.png)

### 14.6. Kiểm chứng lỗi có chủ đích

![Intentional failure detected](evidence/T22/06-runner-failure-detected.png)

### 14.7. Kiểm thử lặp lại ba lần

![Repeated execution passed](evidence/T22/07-runner-repeat-3-passed.png)

### 14.8. Kiểm thử môi trường sạch

![Clean Python environment passed](evidence/T22/08-clean-environment-passed.png)

### 14.9. Báo cáo chi tiết

| Nội dung | JSON | Markdown |
|---|---|---|
| Runner toàn dự án | [JSON](evidence/T22/full-run.json) | [Markdown](evidence/T22/full-run.md) |
| Kiểm chứng lỗi | [JSON](evidence/T22/failure-run.json) | [Markdown](evidence/T22/failure-run.md) |
| Kiểm thử lặp lại | [JSON](evidence/T22/repeat-run.json) | [Markdown](evidence/T22/repeat-run.md) |
| Môi trường sạch | [JSON](evidence/T22/clean-run.json) | [Markdown](evidence/T22/clean-run.md) |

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