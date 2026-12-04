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

![T07 tests](evidence/T07/01-t07-tests-70-passed.png)

**Hình 2. Kết quả 331 test toàn dự án**

![All tests](evidence/T07/02-all-tests-331-passed.png)

**Hình 3. PR #9 được approve**

![PR approved](evidence/T07/03-pr9-approved.png)

**Hình 4. PR #9 đã merge vào develop**

![PR merged](evidence/T07/04-pr9-merged.png)

**Hình 5. GitHub Actions của PR #9 thành công**

![GitHub Actions](evidence/T07/05-github-actions-passed.png)

**Hình 6. Kết quả 10 test tích hợp T06 - T07**

![Pipeline tests](evidence/T07/06-pipeline-tests-10-passed.png)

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
