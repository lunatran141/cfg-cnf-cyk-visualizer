# T24 - Minh chứng đối chứng JFLAP cá nhân TV5

## 1. Thông tin kiểm chứng

| Thuộc tính | Nội dung |
|---|---|
| Thành viên | Tuấn - TV5 |
| Nhiệm vụ hiện tại | T24 |
| Thuật toán đối chứng | T07 - Remove Useless Symbols |
| Ngày thực hiện | 14/12/2026 |
| Công cụ | JFLAP 7.1 |
| Java | OpenJDK 17.0.17 |
| Python | 3.11.9 |
| Nhánh | feature/T24-report-source |
| Commit nền | e459737e98a81fdeec63182ded35cda5221d2d09 |
| Kết quả | PASS |

## 2. Mục tiêu

Trực tiếp sử dụng JFLAP để đối chứng thuật toán loại bỏ ký hiệu vô ích đã triển khai tại T07.

Nội dung kiểm chứng:

- Xác định biến sinh được chuỗi terminal.
- Xác định biến tiếp cận được từ ký hiệu bắt đầu.
- Loại bỏ ký hiệu và luật sinh vô ích.
- So sánh văn phạm kết quả giữa JFLAP và chương trình.
- Kiểm tra kết quả nhận dạng chuỗi.
- Kiểm tra Grammar đầu vào không bị thay đổi.

Hoạt động này đáp ứng yêu cầu sử dụng JFLAP cá nhân của TV5 trong T24.

## 3. Văn phạm đầu vào

```text
S -> AB | a
A -> a
B -> b
C -> c
D -> D
E -> DE
```

Ký hiệu bắt đầu: S.

- Tập biến: V = {S, A, B, C, D, E}.
- Tập terminal: Σ = {a, b, c}.
- Số luật sinh: 7.
- Ngôn ngữ của văn phạm: L(G) = {a, ab}.

File văn phạm: [t24-useless-symbols.jff](t24-useless-symbols.jff).

![Văn phạm ban đầu trên JFLAP](01-jflap-original-grammar.png)

## 4. Quá trình chuyển đổi trên JFLAP

### 4.1. Loại bỏ luật sinh đơn vị

Sử dụng chức năng Convert → Transform Grammar.

JFLAP loại bỏ luật sinh đơn vị D → D.

Sau bước này, văn phạm còn 6 luật sinh.

![Loại bỏ luật sinh đơn vị](01b-jflap-remove-unit.png)

### 4.2. Loại bỏ ký hiệu vô ích

Tiếp tục thực hiện bước Remove Useless Productions.

Tập biến sinh được chuỗi terminal:

V_generating = {S, A, B, C}.

Tập biến tiếp cận được sau khi loại các biến không sinh:

V_reachable = {S, A, B}.

| Biến | Generating | Reachable | Kết quả |
|---|---|---|---|
| S | Có | Có | Giữ lại |
| A | Có | Có | Giữ lại |
| B | Có | Có | Giữ lại |
| C | Có | Không | Loại bỏ |
| D | Không | Không | Loại bỏ |
| E | Không | Không | Loại bỏ |

Văn phạm kết quả:

```text
S -> AB | a
A -> a
B -> b
```

![Kết quả loại bỏ ký hiệu vô ích](02-jflap-remove-useless.png)

JFLAP hiển thị thông báo `Useless removal complete`.

## 5. Đối chiếu cấu trúc văn phạm

Chương trình của nhóm thực thi trực tiếp hàm `removeUseless` trên văn phạm ban đầu.

JFLAP thực hiện loại bỏ luật đơn vị trước bước loại bỏ ký hiệu vô ích. Hai quy trình khác nhau về bước trung gian nhưng cho cùng văn phạm kết quả trong ví dụ này.

| Thuộc tính | Ban đầu | T07 | JFLAP |
|---|---:|---:|---:|
| Số biến | 6 | 3 | 3 |
| Số terminal | 3 | 2 | 2 |
| Số luật sinh | 7 | 4 | 4 |

Số luật sinh giảm 3/7, tương đương 42,86%.

Các điều kiện kiểm chứng:

| Điều kiện | Kết quả |
|---|---|
| Tập luật sinh khớp | PASS |
| Tập biến khớp | PASS |
| Tập terminal khớp | PASS |
| Bảo toàn ký hiệu bắt đầu S | PASS |
| Grammar đầu vào không bị thay đổi | PASS |
| Pipeline CNF hợp lệ | PASS |

## 6. Đối chứng Membership

Mở lại văn phạm ban đầu bằng JFLAP và sử dụng:

Input → Multiple Brute Force Parse → Run Inputs.

![Kết quả nhận dạng chuỗi bằng JFLAP](03-jflap-membership.png)

Kết quả JFLAP được ghi nhận trực tiếp từ giao diện, sau đó đối chiếu với kết quả CYK trên văn phạm đã chuyển đổi CNF của ứng dụng.

| Chuỗi | Lý thuyết | JFLAP | Ứng dụng | Đối chiếu |
|---|---|---|---|---|
| a | Accept | Accept | Accept | PASS |
| ab | Accept | Accept | Accept | PASS |
| b | Reject | Reject | Reject | PASS |
| ba | Reject | Reject | Reject | PASS |
| c | Reject | Reject | Reject | PASS |
| aa | Reject | Reject | Reject | PASS |

- Tổng số chuỗi kiểm chứng: 6.
- Số chuỗi được chấp nhận: 2.
- Số chuỗi bị từ chối: 4.
- Số kết quả trùng khớp: 6/6.
- Tỷ lệ trùng khớp: 100%.

## 7. Minh chứng đối chiếu chương trình

![Kết quả đối chiếu JFLAP với chương trình](04-jflap-application-comparison.png)

Báo cáo chi tiết: [jflap-comparison.json](jflap-comparison.json).

Báo cáo chứa:

- Commit và nhánh thực hiện.
- Thời điểm kiểm chứng.
- Grammar gốc.
- Grammar sau removeUseless.
- Grammar sau pipeline CNF.
- Tập luật sinh đối chiếu từ JFLAP.
- Kết quả từng chuỗi kiểm thử.
- Trạng thái bảo toàn dữ liệu đầu vào.
- Kết quả tổng hợp PASS/FAIL.

Ảnh Terminal được trình bày lại từ báo cáo JSON đã tạo qua lần thực thi thực tế. Các giá trị JFLAP được ghi nhận thủ công từ giao diện đã chạy, không phải kết quả gọi JFLAP tự động bằng Python.

## 8. Mã nguồn liên quan

- `app/services/parser.py`
- `app/algorithms/cnf/remove_useless.py`
- `app/algorithms/cnf/`
- `app/algorithms/cyk/`

Tài liệu thuật toán cá nhân:

[T07 - Remove Useless Symbols](../../T07-remove-useless.md).

Pull Request liên quan:

- [PR #9 - Triển khai T07](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/9).
- [PR #10 - Bổ sung kiểm thử tích hợp](https://github.com/lunatran141/cfg-cnf-cyk-visualizer/pull/10).

## 9. Tài liệu tham khảo

- Hopcroft, J. E., Motwani, R., & Ullman, J. D. (2007). Introduction to Automata Theory, Languages, and Computation. 3rd edition. Pearson/Addison-Wesley.
- Sipser, M. (2013). Introduction to the Theory of Computation. 3rd edition. Cengage Learning.
- JFLAP Project. JFLAP 7.1 Tutorial. https://www.jflap.org/tutorial/frameindex.html
- JFLAP Project. JFLAP Software. https://www.jflap.org/

Mã nguồn trích dẫn sẽ được chuẩn hóa trong danh mục tài liệu tham khảo tổng của T24.

## 10. Hạn chế

- Kiểm chứng trên một văn phạm và sáu chuỗi đại diện.
- Không sử dụng kết quả thực nghiệm hữu hạn để thay thế chứng minh tương đương ngôn ngữ tổng quát.
- JFLAP và chương trình có thể khác nhau về thứ tự các bước biến đổi hoặc quy ước đặt tên biến trung gian.
- Kết quả JFLAP được ghi nhận thủ công từ lần sử dụng trực tiếp trên giao diện.

## 11. Checklist

- [x] Trực tiếp mở và sử dụng JFLAP.
- [x] Tạo file văn phạm JFF.
- [x] Thực hiện loại bỏ luật đơn vị.
- [x] Thực hiện loại bỏ ký hiệu vô ích.
- [x] Kiểm tra 6 chuỗi bằng JFLAP.
- [x] Đối chiếu cấu trúc văn phạm với T07.
- [x] Đối chiếu Membership với ứng dụng.
- [x] Kiểm tra Grammar đầu vào không bị thay đổi.
- [x] Xuất báo cáo JSON.
- [x] Thu thập 5 ảnh minh chứng.
- [x] Ghi chú kết quả đối chứng.

## 12. Kết luận

TV5 đã trực tiếp sử dụng JFLAP 7.1 để đối chứng thuật toán loại bỏ ký hiệu vô ích.

Văn phạm giảm từ 6 xuống 3 biến, từ 3 xuống 2 terminal và từ 7 xuống 4 luật sinh.

Kết quả cấu trúc văn phạm giữa JFLAP và chương trình hoàn toàn trùng khớp trong trường hợp kiểm chứng. Toàn bộ 6 chuỗi nhận dạng đều cho kết quả giống nhau.

Minh chứng này được bàn giao trong bộ report-source T24 để TV4 sử dụng khi biên tập báo cáo cuối kỳ.