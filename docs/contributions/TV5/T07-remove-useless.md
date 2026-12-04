# T07 - Loại bỏ ký hiệu vô ích trong CFG (Remove Useless Symbols)

## 1. Thông tin nhiệm vụ

| Thuộc tính | Nội dung |
|---|---|
| Mã task | T07 |
| Thành viên | Tuấn - TV5 |
| Dự án | CFG-CNF-CYK Visualizer |
| Nhóm công việc | Thuật toán chuyển đổi CNF |
| Nhánh phát triển | feature/T07-remove-useless |
| Commit nền | 4afccdb |
| Đầu vào | Grammar |
| Đầu ra | RemoveUselessResult |
| Hàm chính | removeUseless() |

## 2. Mục tiêu và yêu cầu

T07 thực hiện loại bỏ các ký hiệu vô ích trong văn phạm phi ngữ cảnh (CFG), bao gồm ký hiệu không sinh được chuỗi terminal (non-generating) và ký hiệu không thể tiếp cận từ ký hiệu bắt đầu (unreachable). Thuật toán phải bảo toàn ngôn ngữ L(G), cập nhật tập biến V, tập terminal Σ và tập luật sinh P, đồng thời không làm thay đổi Grammar đầu vào.

| STT | Yêu cầu | Kết quả |
|---:|---|---|
| 1 | Tìm generating variables bằng lặp điểm cố định | Hoàn thành |
| 2 | Loại non-generating và các luật sinh liên quan | Hoàn thành |
| 3 | Tìm reachable symbols từ ký hiệu bắt đầu | Hoàn thành |
| 4 | Loại unreachable và cập nhật V, Σ, P | Hoàn thành |
| 5 | Thực hiện generating trước reachable | Hoàn thành |
| 6 | Xử lý ngôn ngữ rỗng, epsilon và chu trình | Hoàn thành |
| 7 | Cung cấp log trước, trung gian và sau biến đổi | Hoàn thành |
| 8 | Kiểm thử chức năng, hồi quy và không mutation | Hoàn thành |
| 9 | Tài liệu thuật toán và phân tích giới hạn | Hoàn thành |

## 3. Cơ sở lý thuyết

Văn phạm phi ngữ cảnh được biểu diễn bởi G = (V, Σ, P, S), trong đó V là tập biến, Σ là tập terminal, P là tập luật sinh và S là ký hiệu bắt đầu.

- Generating: Biến A có khả năng sinh ra chuỗi w thuộc Σ*, tức A ⇒* w. Chuỗi w có thể là epsilon.
- Non-generating: Biến không thể sinh ra bất kỳ chuỗi terminal nào.
- Reachable: Ký hiệu X có thể xuất hiện trong một dạng câu suy dẫn từ S, tức S ⇒* αXβ.
- Unreachable: Ký hiệu không thể tiếp cận từ S.
- Useful symbol: Ký hiệu xuất hiện trong một quá trình suy dẫn hoàn chỉnh từ S đến chuỗi terminal.
- Useless symbol: Ký hiệu không tham gia được vào quá trình sinh chuỗi terminal từ S.

Thuật toán phải loại non-generating trước, sau đó mới xác định reachable trên văn phạm trung gian. Nếu thực hiện ngược lại, một số biến ban đầu reachable có thể trở thành unreachable sau khi loại các luật chứa biến non-generating.

## 4. Kiến trúc và cấu trúc chương trình

~~~mermaid
flowchart TD
    A[Grammar Input] --> B[Find Generating Variables]
    B --> C[Remove Non-generating]
    C --> D[Intermediate Grammar]
    D --> E[Find Reachable Symbols]
    E --> F[Remove Unreachable]
    F --> G[Output Grammar]
    C --> H[Transformation Log]
    F --> H
    G --> I[RemoveUselessResult]
    H --> I
~~~

| Thành phần | Chức năng |
|---|---|
| find_generating_variables() | Tìm tập generating và các vòng lặp |
| remove_non_generating() | Loại biến non-generating và luật liên quan |
| find_reachable_symbols() | Tìm biến và terminal reachable bằng BFS |
| remove_unreachable() | Loại ký hiệu không reachable |
| removeUseless() | Điều phối toàn bộ thuật toán |
| remove_useless_symbols() | Alias của removeUseless() |
| UselessRuleChange | Lưu thông tin luật sinh bị loại |
| UselessStepLog | Lưu log chi tiết quá trình biến đổi |
| RemoveUselessResult | Chứa Grammar kết quả và log |
| to_dict() | Chuyển kết quả sang dữ liệu tương thích JSON |

T07 tái sử dụng Grammar Model của T02, sử dụng phong cách dataclass và log tương tự T04. Không chỉnh sửa Grammar Model, Parser, Tokenizer hoặc thuật toán removeEpsilon.

## 5. Thuật toán

### 5.1. Tìm generating variables

Khởi tạo tập Generating = ∅. Duyệt các luật sinh A → α; nếu mọi ký hiệu trong α đều thuộc Σ hoặc Generating thì thêm A vào tập generating của vòng hiện tại. Sau mỗi vòng, cập nhật Generating và tiếp tục đến khi không tìm được biến mới. Epsilon được biểu diễn bằng tuple rỗng, do đó luật A → ε thỏa mãn điều kiện generating.

~~~text
Generating = ∅
Iterations = []

Repeat:
    NewGenerating = ∅
    For each A → α:
        If A not in Generating
           and every symbol in α belongs to Σ ∪ Generating:
            Add A to NewGenerating

    If NewGenerating = ∅:
        Break

    Generating = Generating ∪ NewGenerating
    Save NewGenerating to Iterations

Return Generating, Iterations
~~~

Sau khi xác định Generating, loại các biến không thuộc tập này và mọi luật sinh có vế trái hoặc vế phải chứa biến non-generating. Nếu S không generating, trả về văn phạm biểu diễn ngôn ngữ rỗng với V = {S}, Σ = ∅ và P = ∅.

### 5.2. Tìm reachable symbols

Sử dụng BFS với hàng đợi deque, bắt đầu từ ký hiệu S trên văn phạm đã loại non-generating. Khi duyệt luật sinh của một biến, ghi nhận terminal xuất hiện ở vế phải và đưa các biến chưa được thăm vào hàng đợi.

~~~text
ReachableVariables = {S}
ReachableTerminals = ∅
Queue = [S]

While Queue is not empty:
    A = Queue.pop_left()

    For each A → α:
        For each symbol X in α:
            If X is a variable and not visited:
                Add X to ReachableVariables
                Add X to Queue
            Else if X is a terminal:
                Add X to ReachableTerminals

Return ReachableVariables, ReachableTerminals
~~~

Loại các biến, terminal và luật sinh không reachable. Cập nhật V, Σ, P và giữ nguyên ký hiệu bắt đầu.

### 5.3. Thuật toán tổng hợp

~~~text
Input: Grammar G
Output: RemoveUselessResult

1. Kiểm tra kiểu dữ liệu đầu vào.
2. Tìm generating variables bằng lặp điểm cố định.
3. Loại non-generating để tạo Grammar trung gian G1.
4. Tìm reachable symbols trên G1 bằng BFS.
5. Loại unreachable để tạo Grammar kết quả G2.
6. Ghi nhận ký hiệu và luật sinh bị loại.
7. Lưu log trước, trung gian và sau biến đổi.
8. Trả về Grammar G2 và log.
~~~

## 6. Ví dụ minh họa

Văn phạm đầu vào:

~~~text
S -> AB | a
A -> b
B -> B
C -> c
~~~

### Bước 1: Tìm generating

| Vòng | Biến mới tìm được | Generating tích lũy |
|---:|---|---|
| 0 | ∅ | ∅ |
| 1 | S, A, C | S, A, C |
| 2 | ∅ | S, A, C |

Biến B không generating vì B → B không thể kết thúc bằng chuỗi terminal. Loại B → B và S → AB.

Grammar trung gian:

~~~text
S -> a
A -> b
C -> c
~~~

### Bước 2: Tìm reachable

Bắt đầu từ S, chỉ tiếp cận được terminal a. Biến A, C và terminal b, c không reachable trên Grammar trung gian, nên loại bỏ các luật A → b và C → c.

Grammar kết quả:

~~~text
S -> a
~~~

| Thành phần | Ban đầu | Sau non-generating | Sau unreachable |
|---|---|---|---|
| V | {S, A, B, C} | {S, A, C} | {S} |
| Σ | {a, b, c} | {a, b, c} | {a} |
| Số luật sinh | 5 | 3 | 1 |
| Biến bị loại | ∅ | B | A, C |
| Terminal bị loại | ∅ | ∅ | b, c |

Kết quả: L(G) = L(G') = {a}. Tổng cộng loại 3 biến, 2 terminal và 4 luật sinh.

## 7. Tính đúng đắn và bảo toàn ngôn ngữ

Gọi G là văn phạm ban đầu, G1 là văn phạm sau khi loại non-generating và G2 là văn phạm sau khi loại unreachable.

**Loại non-generating:** Mọi quá trình suy dẫn thành công từ S đến chuỗi terminal w chỉ có thể sử dụng các biến generating. Nếu một biến non-generating xuất hiện trong quá trình suy dẫn, biến đó không thể chuyển thành chuỗi terminal hoàn chỉnh. Vì vậy, loại các biến non-generating và luật liên quan không làm mất chuỗi thuộc L(G). Nếu S không generating thì L(G) = ∅.

**Loại unreachable:** Mọi ký hiệu xuất hiện trong quá trình suy dẫn từ S đều reachable. Các ký hiệu unreachable và luật sinh của chúng không được sử dụng trong bất kỳ quá trình suy dẫn nào bắt đầu từ S. Vì vậy, loại chúng không làm thay đổi ngôn ngữ.

Suy ra:

L(G) = L(G1) = L(G2).

Hai giai đoạn chỉ loại bỏ luật sinh, không bổ sung luật sinh mới nên không tạo ra chuỗi ngoài ngôn ngữ ban đầu. Kết quả chứng minh áp dụng cho CFG có cấu trúc hợp lệ.

## 8. Cấu trúc kết quả và log

Hàm removeUseless(grammar: Grammar) trả về RemoveUselessResult gồm grammar và log. Kết quả hỗ trợ to_dict() để tích hợp với API và giao diện trực quan hóa.

| Thuộc tính log | Ý nghĩa |
|---|---|
| step | Tên bước remove_useless |
| generating_variables | Danh sách biến generating |
| generating_iterations | Biến mới tìm được qua từng vòng |
| non_generating_variables | Danh sách biến non-generating |
| reachable_variables | Các biến reachable |
| reachable_terminals | Các terminal reachable |
| unreachable_variables | Biến unreachable trên Grammar trung gian |
| unreachable_terminals | Terminal unreachable trên Grammar trung gian |
| removed_variables | Tổng số biến bị loại dưới dạng danh sách |
| removed_terminals | Các terminal bị loại |
| removed_rules | Danh sách luật sinh bị loại |
| rule_count_before | Số luật sinh ban đầu |
| rule_count_after | Số luật sinh sau biến đổi |
| empty_language | Cờ nhận biết ngôn ngữ rỗng |
| grammar_before | Grammar ban đầu |
| grammar_after_generating | Grammar trung gian |
| grammar_after | Grammar kết quả |
| warnings | Danh sách cảnh báo |

Mỗi UselessRuleChange chứa action, lhs, rhs, reason và phase. Kết quả JSON bổ sung trường rule để hiển thị luật sinh dễ đọc. Phase nhận giá trị non_generating hoặc unreachable.

Ví dụ một luật bị loại:

~~~json
{
    "action": "removed",
    "lhs": "S",
    "rhs": ["A", "B"],
    "rule": "S -> A B",
    "reason": "Luật sinh không thể tham gia sinh chuỗi terminal từ ký hiệu bắt đầu.",
    "phase": "non_generating"
}
~~~

Các danh sách ký hiệu và luật sinh trong log được sắp xếp để đảm bảo kết quả nhất quán. Grammar đầu ra được tạo mới, không thay đổi Grammar đầu vào.

## 9. Xử lý trường hợp biên

| Trường hợp | Phương pháp xử lý |
|---|---|
| Grammar sạch | Trả về bản sao tương đương |
| Start symbol không generating | Giữ start symbol, loại toàn bộ terminal và production |
| Grammar không có production | Trả về ngôn ngữ rỗng |
| Grammar sinh epsilon | Giữ epsilon nếu luật sinh hữu ích |
| Chu trình không sinh terminal | Loại các biến trong chu trình |
| Chu trình sinh được terminal | Giữ nếu reachable |
| Biến không có production | Xem là non-generating |
| Terminal không được sử dụng | Loại khỏi Σ |
| Start symbol S0 | Giữ nguyên ký hiệu bắt đầu |
| Input không phải Grammar | Phát sinh TypeError |
| Chạy thuật toán nhiều lần | Grammar kết quả không đổi |
| Thay đổi Grammar kết quả | Không ảnh hưởng Grammar đầu vào |

Lưu ý: L(G) = ∅ khác với L(G) = {ε}. Không được thêm S → ε khi S không generating, vì điều đó làm thay đổi ngôn ngữ. Trong trường hợp ngôn ngữ rỗng, S được giữ lại như một ngoại lệ cấu trúc để đảm bảo văn phạm vẫn có ký hiệu bắt đầu.

## 10. Phân tích độ phức tạp

Quy ước n = |V|, t = |Σ|, p = |P|, m là tổng số ký hiệu xuất hiện ở vế phải các luật sinh.

| Giai đoạn | Thời gian | Bộ nhớ bổ sung |
|---|---|---|
| Tìm generating | O((n+1)(n+t+p+m)) | O(n+t) |
| Loại non-generating | O(n+t+p+m) | O(n+t+p+m) |
| Tìm reachable bằng BFS | O(n+p+m) | O(n+t) |
| Loại unreachable | O(n+t+p+m) | O(n+t+p+m) |
| Tạo log | O(n+t+p+m), chưa tính sắp xếp | O(n+t+p+m) |

Mỗi vòng lặp generating bổ sung ít nhất một biến hoặc kết thúc, do đó có tối đa n vòng bổ sung và một vòng kiểm tra kết thúc. BFS chỉ đưa mỗi biến vào hàng đợi tối đa một lần.

Độ phức tạp thời gian tổng quát theo phần xử lý cốt lõi là O((n+1)(n+t+p+m)), chưa tính chi phí sắp xếp và sao chép dữ liệu. Bộ nhớ bổ sung là O(n+t+p+m), bao gồm Grammar mới, hàng đợi và log.

Các biểu thức trên giả định thao tác tra cứu set/dictionary có chi phí trung bình O(1). Phiên bản thực tế còn sử dụng sorted() để đảm bảo determinism, nên phát sinh chi phí sắp xếp. Đây là phân tích lý thuyết, không phải kết quả benchmark.

## 11. Kiểm thử

Môi trường kiểm thử: Windows, Python 3.11.9, Pytest 9.2.0, VS Code, PowerShell và môi trường ảo .venv.

### 11.1. Kiểm thử chức năng

| Mã | Nội dung | Kết quả |
|---|---|---|
| US01 | Grammar sạch | PASS |
| US02 | Loại non-generating | PASS |
| US03 | Loại unreachable | PASS |
| US04 | Đúng thứ tự hai giai đoạn | PASS |
| US05 | Generating qua nhiều vòng | PASS |
| US06 | Chu trình không generating | PASS |
| US07 | Chu trình generating | PASS |
| US08 | Ngôn ngữ rỗng | PASS |
| US09 | Bảo toàn epsilon | PASS |
| US10 | Biến có tập production rỗng | PASS |
| US11 | Terminal không sử dụng | PASS |
| US12 | Giữ start symbol S0 | PASS |
| US13 | Không mutation | PASS |
| US14 | Determinism | PASS |
| US15 | JSON và log | PASS |
| US16 | Tích hợp với T04 | PASS |
| US17 | Input sai kiểu | PASS |
| US18 | Idempotence | PASS |
| US19 | Grammar không có production | PASS |
| US20 | Số luật sinh bị loại | PASS |

Kết quả: 20/20 PASS, không có trường hợp thất bại.

### 11.2. Unit test tự động

| Test class | Số test | PASS | FAIL |
|---|---:|---:|---:|
| TestGeneratingVariables | 10 | 10 | 0 |
| TestRemoveNonGenerating | 8 | 8 | 0 |
| TestReachableSymbols | 8 | 8 | 0 |
| TestRemoveUnreachable | 8 | 8 | 0 |
| TestRemoveUseless | 16 | 16 | 0 |
| TestUselessLogAndIntegration | 10 | 10 | 0 |
| Tổng T07 | 60 | 60 | 0 |
| Hồi quy T01-T05 | 242 | 242 | 0 |
| Toàn dự án | 302 | 302 | 0 |

### 11.3. Kết quả thực tế

~~~text
T07 REMOVE USELESS TEST SUMMARY
Total  : 20
Passed : 20
Failed : 0
RESULT : ALL TESTS PASSED

60 passed in 0.27s
302 passed in 0.63s
~~~

Bộ 20 kiểm thử chức năng được chạy riêng bằng script. Bộ 60 unit test T07 được lưu trong tests/test_remove_useless.py và đã nằm trong tổng 302 test Pytest, không cộng thêm 20 test chức năng vào tổng số này.

Lệnh tái lập kiểm thử:

~~~powershell
python -m pytest tests/test_remove_useless.py -v
python -m pytest -q
~~~

Kết quả cho thấy T07 đáp ứng các trường hợp kiểm thử đã thiết kế và không làm hỏng 242 test có sẵn trên commit nền.

## 12. Tích hợp với pipeline CNF

Thứ tự chuyển đổi dự kiến:

~~~text
Parser CFG
    -> removeEpsilon()
    -> removeUnit()
    -> removeUseless()
    -> Terminal Replacement / Binarization
    -> CNF Validator
~~~

Cách sử dụng T07 độc lập:

~~~python
from app.services.parser import parseGrammar
from app.algorithms.cnf import removeUseless

parsed = parseGrammar("S -> A | a\nA -> A")

if parsed.success:
    result = removeUseless(parsed.grammar)
    print(result.grammar.to_dict())
    print(result.log.to_dict())
~~~

T07 đã kiểm thử tích hợp với removeEpsilon của T04, bao gồm trường hợp biến không còn production và bảo toàn epsilon tại start symbol mới. T06 sử dụng kiểu trả về tuple[Grammar, dict], trong khi T04 và T07 sử dụng dataclass; pipeline cần điều phối đúng kiểu kết quả của từng hàm. T07 chưa kiểm thử tích hợp trực tiếp với T06 do T06 chưa được merge vào commit nền.

## 13. Các file đóng góp

| File | Thay đổi | Nội dung |
|---|---|---|
| app/algorithms/cnf/remove_useless.py | Tạo mới | Thuật toán, log và kết quả T07 |
| app/algorithms/cnf/__init__.py | Cập nhật | Export các thành phần T07 |
| tests/test_remove_useless.py | Tạo mới | 60 unit test tự động |
| docs/contributions/TV5/T07-remove-useless.md | Tạo mới | Tài liệu bàn giao |

Phạm vi T07 gồm 3 file mới và 1 file cập nhật. Không chủ động chỉnh sửa các module thuật toán của thành viên khác.

## 14. Hạn chế và hướng phát triển

- Thuật toán giả định Grammar có cấu trúc CFG hợp lệ, không thay thế bước kiểm tra cú pháp của Parser.
- Lặp điểm cố định có thể phải quét lại toàn bộ luật sinh nhiều lần với Grammar lớn; có thể tối ưu bằng worklist và đồ thị phụ thuộc.
- Log lưu ba trạng thái Grammar nên làm tăng bộ nhớ sử dụng.
- Trường hợp start symbol không generating được rút gọn ngay thành Grammar biểu diễn ngôn ngữ rỗng; các luật còn lại bị loại cùng giai đoạn này.
- Các dictionary snapshot trong log chưa được sao chép sâu khi gọi to_dict().
- Chưa kiểm thử determinism giữa nhiều tiến trình với PYTHONHASHSEED khác nhau.
- Chưa kiểm thử tích hợp trực tiếp với T06, T08 và CYK.
- Chưa benchmark trên Grammar có kích thước lớn.
- Chưa xác nhận Docker build và CI của T07.

## 15. Checklist bàn giao

- [x] Tìm generating variables bằng lặp điểm cố định.
- [x] Loại non-generating và luật sinh liên quan.
- [x] Tìm reachable symbols bằng BFS.
- [x] Loại unreachable và cập nhật V, Σ, P.
- [x] Đảm bảo đúng thứ tự generating trước reachable.
- [x] Xử lý ngôn ngữ rỗng, epsilon và chu trình.
- [x] Không mutation Grammar đầu vào.
- [x] Kiểm thử determinism và idempotence.
- [x] Log trước, trung gian và sau biến đổi.
- [x] Hỗ trợ JSON serialization.
- [x] Export removeUseless.
- [x] Kiểm thử chức năng 20/20 PASS.
- [x] Unit test T07 đạt 60/60 PASS.
- [x] Toàn dự án đạt 302/302 PASS.
- [x] Hoàn thành tài liệu Markdown.
- [ ] Rà soát Git và staging.
- [ ] Commit và push.
- [ ] GitHub Actions - test.
- [ ] GitHub Actions - docker-build.
- [ ] Pull Request, review và merge vào develop.

## 16. Tài liệu tham khảo và công cụ hỗ trợ

1. Hopcroft, Motwani & Ullman. Introduction to Automata Theory, Languages, and Computation, 3rd Edition. Pearson.
2. Michael Sipser. Introduction to the Theory of Computation, 3rd Edition. Cengage Learning.
3. Python 3.11 Documentation - collections: https://docs.python.org/3.11/library/collections.html
4. Python 3.11 Documentation - dataclasses: https://docs.python.org/3.11/library/dataclasses.html
5. Pytest Documentation: https://docs.pytest.org/
6. Tài liệu nội bộ T02, T03, T04 và T05 của nhóm.

ChatGPT được sử dụng để hỗ trợ phân tích thuật toán, xây dựng mã nguồn, thiết kế test case, giải thích kết quả và soạn tài liệu. Thành viên thực hiện chịu trách nhiệm kiểm tra mã nguồn, chạy kiểm thử, xác minh kết quả và thao tác Git.

## 17. Kết luận

T07 hoàn thành thuật toán loại bỏ ký hiệu vô ích bằng hai giai đoạn: tìm và loại non-generating bằng lặp điểm cố định, sau đó tìm và loại unreachable bằng BFS. Thuật toán bảo toàn ngôn ngữ đối với CFG hợp lệ, giữ nguyên Grammar đầu vào, hỗ trợ log và JSON phục vụ trực quan hóa. Kết quả kiểm thử local đạt 20/20 test chức năng, 60/60 unit test T07 và 302/302 test toàn dự án. T07 sẵn sàng cho bước rà soát, kiểm thử CI và tích hợp vào pipeline CNF.
