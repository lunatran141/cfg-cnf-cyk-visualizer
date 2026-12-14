# T24 – Checklist nội dung và minh chứng còn thiếu

Tuấn – TV5 | snapshot e459737e98a81fdeec63182ded35cda5221d2d09 | 14/12/2026.

Đ = có nội dung; B = có một phần hoặc cần xác nhận; T = chưa tìm thấy; K = không áp dụng trực tiếp. Đây là đánh giá nội dung tài liệu, không phải chấm điểm thành viên hay xác minh chạy lại. Code có đường dẫn/pseudocode được tính là có nguồn để truy xuất, không khẳng định đã đọc mọi file code. Các mục trích dẫn Đ vẫn có thể thiếu metadata.

| Nguồn | LT | I/O | TT | Code | Test | Biên | CP | TD | Vị trí gốc và việc còn thiếu |
|---|---|---|---|---|---|---|---|---|---|
| [T01 - TV1](tai-lieu-goc.md#source-01) | B | Đ | K | Đ | Đ | Đ | K | T | §5,7–13,16–20: Nguồn Flask/Docker/CI; ảnh skeleton và rulesets còn checkbox mở; dùng T21B cho runtime hiện tại. |
| [T02 - TV5](tai-lieu-goc.md#source-02) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | T | §3–13,16: Thiếu danh mục nguồn CFG; checklist ảnh/CI lịch sử chưa cập nhật; TV5 gắn REF01/02/03 sau xác nhận. |
| [T03 - TV5](tai-lieu-goc.md#source-03) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | B | §4–11,15,18–20: Có nguồn Python/Pytest; bổ sung nguồn lý thuyết CFG, ngày truy cập; log ảnh lịch sử chưa lưu trong Markdown. |
| [T04 - TV2](tai-lieu-goc.md#source-04) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | Đ | §3–10,13–14: Chuẩn hóa năm sách, metadata slide; ảnh toàn dự án/CI còn checkbox mở. |
| [T05 - TV2](tai-lieu-goc.md#source-05) | Đ | Đ | Đ | Đ | Đ | Đ | K | B | §3–6,9–10: Phương pháp oracle rõ; không yêu cầu độ phức tạp thuật toán mới, có cảnh báo 2^k; xác nhận nguồn và năm. |
| [T06 - TV3](tai-lieu-goc.md#source-06) | Đ | B | Đ | Đ | Đ | Đ | Đ | B | §3–7: Có ví dụ trong ma trận, cần contract I/O tập trung và nguồn định lý cụ thể; nguồn đối chứng JFLAP được ghi nhận tại T21/T23. |
| [T07 - TV5](tai-lieu-goc.md#source-07) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | B | §2–10,13: Nguồn sách thiếu năm/URL; ngày truy cập Python/Pytest thiếu; minh chứng T24 bổ trợ. |
| [T08 - TV3](tai-lieu-goc.md#source-08) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | T | §2–5: Thiếu danh mục nguồn; giữ ví dụ và tên biến trung gian theo implementation. |
| [T09 - TV2](tai-lieu-goc.md#source-09) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | Đ | §3–7,10–11: Ảnh 46/399 là mốc trước fix, số 53/442 là sau fix; năm sách và ngày truy cập cần chuẩn hóa. |
| [T10 - TV3](tai-lieu-goc.md#source-10) | B | Đ | Đ | Đ | Đ | Đ | T | T | §2–5: Luồng UI/API và minh chứng có; nguồn kỹ thuật và phân tích chi phí frontend chưa rõ. |
| [T11 - TV1](tai-lieu-goc.md#source-11) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | T | §2–8,10–12: Nguồn thuật toán/bảng băm chưa nêu; tách chi phí validate, copy set và index. |
| [T12 - TV2](tai-lieu-goc.md#source-12) | Đ | Đ | Đ | Đ | Đ | Đ | B | Đ | §3–6,8–9: Có chi phí snapshot, chưa tổng hợp thời gian adapter; ảnh test/CI checklist mở; nguồn Python đã ghi. |
| [T13 - TV1](tai-lieu-goc.md#source-13) | Đ | Đ | Đ | Đ | Đ | Đ | B | T | §2–5: Bổ sung phân tích khởi tạo từ T16 §6.1, xác nhận TV1; nguồn ngoài chưa nêu. |
| [T14 - TV1](tai-lieu-goc.md#source-14) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | T | §2–7: Có edge case epsilon/token lạ dù bộ dò không bắt; nguồn CYK chưa nêu; chi phí trace xem T16/T23. |
| [T15 - TV1](tai-lieu-goc.md#source-15) | Đ | Đ | Đ | Đ | Đ | Đ | K | B | §2–7: Có oracle/idempotence và JFLAP; nguồn Hopcroft nhắc tên chưa đủ metadata; độ phức tạp nằm ở thuật toán được test. |
| [T16 - TV2](tai-lieu-goc.md#source-16) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | Đ | §3–8,10–11: Nguồn Earley/JFLAP có; xác nhận metadata. Cận O(n³|P|) cần phân biệt chi phí duyệt cặp và ghi trace. |
| [T17 - TV3](tai-lieu-goc.md#source-17) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | T | §3–5: Nguồn công thức chưa nêu; estimated_operations không phải số phép đo thực tế. |
| [T18 - TV4](tai-lieu-goc.md#source-18) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | B | §3–10,15–16: Có slide trang cụ thể, thiếu metadata; tách bộ nhớ cây, bảng và backpointer. |
| [T19 - TV4](tai-lieu-goc.md#source-19) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | Đ | §4–9,12: Có Sipser và nguồn nội bộ; bổ sung ngày truy cập, không cộng Node tests vào pytest như ca độc lập. |
| [T20 - TV4](tai-lieu-goc.md#source-20) | Đ | Đ | Đ | Đ | Đ | Đ | B | B | §3–8,11–12: Có contract và nguồn nội bộ; bổ sung chi phí dựng bảng/trace theo trạng thái thực tế nếu cần. |
| [T21A - TV4](tai-lieu-goc.md#source-21) | B | Đ | Đ | Đ | Đ | Đ | B | B | §3–10: Nguồn nội bộ và JFLAP có; nêu giới hạn web và chi phí tích hợp, không tự suy ra benchmark chung. |
| [T21A-DEMO - TV4](tai-lieu-goc.md#source-22) | K | Đ | K | K | Đ | Đ | K | B | §1–5: Kịch bản demo bổ trợ, không phải task thuật toán; không chấm code/độ phức tạp riêng. |
| [T21B - TV1](tai-lieu-goc.md#source-23) | B | Đ | K | Đ | Đ | Đ | K | T | §3–9: Docker runtime có minh chứng dạng link; nguồn Flask/Docker/CI cần TV1 xác nhận; không áp độ phức tạp thuật toán. |
| [T22 - TV5](tai-lieu-goc.md#source-24) | Đ | Đ | Đ | Đ | Đ | Đ | B | Đ | §4–16,18: Thiếu phân tích chi phí tổng Runner; không tự điền; Docker runner chưa kiểm chứng; nguồn online thiếu ngày truy cập. |
| [T23 - TV3](tai-lieu-goc.md#source-25) | Đ | Đ | Đ | Đ | Đ | Đ | Đ | B | §2–8: Có benchmark và nguồn dữ liệu; 20 ca JFLAP là tham chiếu ghi sẵn, không gọi jar; ghi nhận nguồn tham chiếu T21 cho TV3, không tính là lần chạy trực tiếp độc lập. |

## Kiểm kê JFLAP theo thành viên

| TV | Nguồn và minh chứng | Kết luận |
|---|---|---|
| TV1 | [T15 - TV1](tai-lieu-goc.md#source-15); [ảnh CNF](../contributions/TV1/evidence/T15/04-jflap-cnf.png) | Có ghi chú đối chứng, không yêu cầu chạy lại. |
| TV2 | [T16 - TV2](tai-lieu-goc.md#source-16); [ảnh 5 chuỗi](../contributions/TV2/evidence/T16/t16-jflap-result.png) | 5/5 theo báo cáo cá nhân. |
| TV3 | [T23 - TV3](tai-lieu-goc.md#source-25) §6, 8; [Minh chứng tham chiếu T21](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png) | Đã ghi nhận nguồn đối chứng tham chiếu T21; 20/20 ca tham chiếu T15/T16 và 3/3 ca Java từ T21. Không xác nhận chạy trực tiếp độc lập. |
| TV4 | [T21A - TV4](tai-lieu-goc.md#source-21); [ảnh GUI](../contributions/TV4/evidence/T21/10-jflap-test-accepted-rejected.png), [JSON](../contributions/TV4/evidence/T21/jflap/verification.json) | GUI 2 ca, Java 3 ca; không tính lặp. |
| TV5 | [Ghi chú](../contributions/TV5/evidence/T24/jflap-verification.md), [JSON](../contributions/TV5/evidence/T24/jflap-comparison.json) | 5 ảnh, 6/6 chuỗi, cấu trúc khớp, 8/8 file local đã kiểm tra. |

Đã ghi nhận nguồn đối chứng JFLAP cho 5/5 thành viên: 4/5 có minh chứng trực tiếp và TV3 sử dụng kết quả tham chiếu T21 trong T23. Theo phương án tổng hợp của TV5, không yêu cầu chạy lại. Việc chấp nhận minh chứng tham chiếu thay cho minh chứng cá nhân độc lập thuộc quyết định của Leader. Không kiểm tra pixel từng ảnh của TV1–TV4 trong lần tổng hợp này.

## Checklist rubric T24

| Yêu cầu | Trạng thái | Việc còn lại |
|---|---|---|
| 1. Thu file/task/branch/PR/nguồn | Một phần | 25/25 tài liệu, 193 link đã chuyển; nguồn từng TV chờ xác nhận. |
| 2. Thuật ngữ và loại trùng | Đã tổng hợp bản nguồn | TV4 duyệt cách trình bày, giữ mã hàm nguyên. |
| 3. Rà soát 8 tiêu chí | Đã lập ma trận | Chủ phần xác nhận ô B/T, không viết thay. |
| 4. JFLAP | Đã kiểm kê 5/5 nguồn đối chứng | TV5 hoàn thành trực tiếp; TV3 tham chiếu T21/T23. Có 4/5 minh chứng trực tiếp; Leader quyết định việc chấp nhận hình thức tham chiếu. |
| 5. Danh mục tối thiểu | Có bản làm việc | Thiếu metadata slide, nguồn Flask/Docker xác nhận. |
| 6. Metadata và mã trích dẫn | Một phần | Chưa đủ ngày truy cập, bản sách/slide; không tự điền. |
| 7. Phân nguồn | Đã phân | Chưa nhận đủ phản hồi. |
| 8. Bàn giao | Chờ | Kiểm tra file trên local, PR/review, gửi TV4 cùng checklist. |

## Việc cần thực hiện trước khi chốt

- [ ] TV1 xác nhận nguồn Flask/Docker/CI, nguồn CYK và minh chứng T01 còn mở.
- [ ] TV2 xác nhận metadata slide, năm sách và ảnh T04/T09/T12 còn mở hoặc mốc lịch sử.
- [ ] TV3 xác nhận nguồn T06/T08/T10/T17/T23.
- [x] Ghi nhận nguồn đối chứng JFLAP tham chiếu T21/T23 của TV3.
- [ ] TV4 xác nhận tài liệu slide/backpointer, cách quy đổi chỉ số và phần chi phí UI còn thiếu.
- [ ] TV5 bổ sung nguồn T02, ngày truy cập tài liệu cá nhân và chi phí Runner nếu cần; không ghi Docker runner PASS.
- [ ] Kiểm tra số test hiện tại trên commit bàn giao nếu dùng số liệu mới; T22 871/26 là mốc T22, không phải số mới nhất mặc định sau T23.
- [ ] Xác nhận URL/ngày truy cập và trích dẫn REF trước khi xuất báo cáo.
- [ ] Kiểm tra đường dẫn bộ report-source và bàn giao TV4.
