"use strict";

/**
 * Bộ ví dụ mẫu cho giao diện nhập văn phạm CFG.
 */
const EXAMPLES = {
    cyk_classic: {
        grammar: [
            "S -> AB | BC",
            "A -> BA | a",
            "B -> CC | b",
            "C -> AB | a",
        ].join("\n"),
        startSymbol: "S",
        word: "baaba",
    },
    cfg_general: {
        grammar: [
            "S -> a A b | B | ε",
            "A -> a A | a",
            "B -> C",
            "C -> c",
        ].join("\n"),
        startSymbol: "S",
        word: "aab",
    },
    arithmetic: {
        grammar: [
            "E -> E + T | T",
            "T -> T * id | id",
        ].join("\n"),
        startSymbol: "E",
        word: "id + id * id",
    },
    syntax_errors: {
        grammar: [
            "S -> A B",
            "A a | b",
            "b -> c",
            "C -> a | ",
            "D -> ε a",
        ].join("\n"),
        startSymbol: "S",
        word: "ab",
    },
    cfg_full_5_steps: {
        grammar: [
            "S -> aAb | B | ε",
            "A -> aA | b | ε",
            "B -> C",
            "C -> c",
            "D -> Dd",
            "E -> e",
        ].join("\n"),
        startSymbol: "S",
        word: "aabb",
    },
};

const ERROR_CODE_LABELS = {
    REQUEST_TIMEOUT: "Hết thời gian chờ",
    PROCESSING_LIMIT_EXCEEDED: "Dữ liệu vượt giới hạn trình diễn",
    CNF_VALIDATION_FAILED: "Chuyển đổi CNF chưa thành công",
    EMPTY_INPUT: "Chưa nhập văn phạm",
    INVALID_INPUT_TYPE: "Sai kiểu dữ liệu",
    INVALID_SYMBOL: "Ký hiệu không hợp lệ",
    MISSING_ARROW: "Thiếu mũi tên",
    MULTIPLE_ARROWS: "Nhiều mũi tên",
    INVALID_LHS: "Vế trái không hợp lệ",
    EMPTY_RHS: "Vế phải rỗng",
    EMPTY_PRODUCTION: "Nhánh sinh rỗng",
    INVALID_EPSILON: "Dùng ε sai vị trí",
    UNDEFINED_VARIABLE: "Biến chưa định nghĩa",
    INVALID_START_SYMBOL: "Biến bắt đầu sai",
    EMPTY_WORD: "Thiếu chuỗi kiểm tra",
    INVALID_JSON: "Yêu cầu không hợp lệ",
    PAYLOAD_TOO_LARGE: "Dữ liệu quá lớn",
    INTERNAL_ERROR: "Lỗi máy chủ",
    NETWORK_ERROR: "Lỗi kết nối",
    SERVER_ERROR: "Lỗi phản hồi",
    REQUEST_ERROR: "Lỗi gửi yêu cầu",
};

const SYMBOL_SUBSCRIPT_RE =
    /(^|[^A-Za-z0-9_])(?:([A-Z][0-9]*)((?:_[A-Z0-9]+)+)('*)|([A-Z])([0-9]+)('*))(?![A-Za-z0-9_])/g;

/**
 * Hiển thị văn bản có định dạng chỉ số dưới (ví dụ T_A -> Tₐ, S0 -> S₀, B1 -> B₁)
 * bằng DOM thuần để không phụ thuộc innerHTML.
 */
function renderFormattedSymbols(element, text) {
    element.textContent = "";
    if (!text) {
        return;
    }

    const fragment = document.createDocumentFragment();
    let lastIndex = 0;

    SYMBOL_SUBSCRIPT_RE.lastIndex = 0;
    let match = SYMBOL_SUBSCRIPT_RE.exec(text);
    while (match !== null) {
        const [fullMatch, prefix, underBase, underRest, underPrime, numBase, numDigits, numPrime] = match;
        const matchStart = match.index;

        if (matchStart > lastIndex) {
            fragment.appendChild(document.createTextNode(text.slice(lastIndex, matchStart)));
        }
        if (prefix) {
            fragment.appendChild(document.createTextNode(prefix));
        }

        const base = underBase || numBase;
        const subText = underRest
            ? underRest.slice(1).replace(/_/g, "").toLowerCase()
            : numDigits;
        const primes = underPrime || numPrime || "";

        fragment.appendChild(document.createTextNode(base));
        const sub = document.createElement("sub");
        sub.className = "sym-sub";
        sub.textContent = subText;
        fragment.appendChild(sub);

        if (primes) {
            fragment.appendChild(document.createTextNode(primes));
        }

        lastIndex = matchStart + fullMatch.length;
        match = SYMBOL_SUBSCRIPT_RE.exec(text);
    }

    if (lastIndex < text.length) {
        fragment.appendChild(document.createTextNode(text.slice(lastIndex)));
    }

    element.appendChild(fragment);
}

/* DOM Elements */
const grammarForm = document.querySelector("#grammar-form");
const grammarInput = document.querySelector("#grammar-input");
const startSymbolInput = document.querySelector("#start-symbol-input");
const wordInput = document.querySelector("#word-input");

const exampleSelect = document.querySelector("#example-select");
const loadExampleButton = document.querySelector("#load-example-button");
const parseButton = document.querySelector("#parse-button");
const cnfButton = document.querySelector("#cnf-button");
const cykButton = document.querySelector("#cyk-button");
const resetButton = document.querySelector("#reset-button");

const codeEditor = document.querySelector("#code-editor");
const lineNumbers = document.querySelector("#line-numbers");
const lineCounter = document.querySelector("#line-counter");
const toolChips = document.querySelectorAll(".tool-chip");

const grammarFieldError = document.querySelector("#grammar-field-error");
const startFieldError = document.querySelector("#start-field-error");
const wordFieldError = document.querySelector("#word-field-error");

const resultPanel = document.querySelector(".result-panel");
const emptyResult = document.querySelector("#empty-result");
const errorPanel = document.querySelector("#error-panel");
const errorSummaryTitle = document.querySelector("#error-summary-title");
const errorCountBadge = document.querySelector("#error-count-badge");
const errorList = document.querySelector("#error-list");
const resultContent = document.querySelector("#result-content");

const metaStart = document.querySelector("#meta-start");
const metaVars = document.querySelector("#meta-vars");
const metaTerms = document.querySelector("#meta-terms");
const metaRules = document.querySelector("#meta-rules");
const grammarSymbols = document.querySelector("#grammar-symbols");
const grammarOutput = document.querySelector("#grammar-output");
const grammarAnalysis = document.querySelector("#grammar-analysis");
const grammarAnalysisList = document.querySelector("#grammar-analysis-list");
const wordOutput = document.querySelector("#word-output");
const wordWarning = document.querySelector("#word-warning");

const cnfCard = document.querySelector("#cnf-card");
const cnfStepsSummary = document.querySelector("#cnf-steps-summary");
const cnfOutput = document.querySelector("#cnf-output");

const cykCard = document.querySelector("#cyk-card");
const cykStatusMessage = document.querySelector("#cyk-status-message");

let activeErrorLines = new Set();
let isBusy = false;
let requestVersion = 0;
let activeController = null;
const REQUEST_TIMEOUT_MS = 30_000;

// Hủy request khi input/reset thay đổi để không hiển thị kết quả cũ.
function invalidatePendingRequest() {
    requestVersion += 1;
    activeController?.abort();
    activeController = null;
    setBusyState(false);
}

/**
 * Cập nhật cột số dòng đồng bộ với nội dung textarea và highlight dòng lỗi.
 */
function updateLineNumbers() {
    const lines = grammarInput.value.split("\n");
    const count = Math.max(lines.length, 1);

    lineCounter.textContent = `${count} dòng`;
    lineNumbers.innerHTML = "";

    const fragment = document.createDocumentFragment();
    for (let i = 1; i <= count; i += 1) {
        const span = document.createElement("span");
        span.className = activeErrorLines.has(i)
            ? "line-num-row line-error"
            : "line-num-row";
        span.textContent = String(i);
        fragment.appendChild(span);
    }
    lineNumbers.appendChild(fragment);
    lineNumbers.scrollTop = grammarInput.scrollTop;
}

/**
 * Đặt trạng thái nút bấm khi đang gọi API để tránh gửi trùng lặp.
 */
function setBusyState(busy) {
    isBusy = busy;
    parseButton.disabled = busy;
    cnfButton.disabled = busy;
    cykButton.disabled = busy;
    loadExampleButton.disabled = busy;

    if (resultPanel) {
        resultPanel.setAttribute("aria-busy", busy ? "true" : "false");
    }
}

/**
 * Xóa các thông báo lỗi inline ở các trường nhập.
 */
function clearFieldErrors() {
    grammarFieldError.hidden = true;
    grammarFieldError.textContent = "";
    startFieldError.hidden = true;
    startFieldError.textContent = "";
    wordFieldError.hidden = true;
    wordFieldError.textContent = "";

    codeEditor.classList.remove("has-error");
    startSymbolInput.classList.remove("has-error");
    wordInput.classList.remove("has-error");
}

/**
 * Ẩn kết quả/lỗi cũ khi người dùng chỉnh sửa dữ liệu đầu vào hoặc nạp ví dụ mới.
 */
function markInputChanged() {
    invalidatePendingRequest();
    window.CYKTableView?.reset();
    window.ParseTreeView?.reset();

    if (!resultContent.hidden || !errorPanel.hidden) {
        resultContent.hidden = true;
        errorPanel.hidden = true;
        cnfCard.hidden = true;
        cykCard.hidden = true;
        emptyResult.hidden = false;
    }
}

/**
 * Đưa khu vực kết quả về trạng thái chờ dữ liệu.
 */
function showWaitingState() {
    invalidatePendingRequest();
    window.CYKTableView?.reset();
    window.ParseTreeView?.reset();

    activeErrorLines = new Set();
    clearFieldErrors();
    updateLineNumbers();

    emptyResult.hidden = false;
    errorPanel.hidden = true;
    resultContent.hidden = true;
    cnfCard.hidden = true;
    cykCard.hidden = true;
}

/**
 * Di chuyển con trỏ tới đúng dòng (1-based) trong textarea CFG.
 */
function focusGrammarLine(lineNumber) {
    if (!lineNumber || lineNumber < 1) {
        grammarInput.focus();
        return;
    }

    const lines = grammarInput.value.split("\n");
    const targetIdx = Math.min(lineNumber - 1, lines.length - 1);

    let startOffset = 0;
    for (let i = 0; i < targetIdx; i += 1) {
        startOffset += lines[i].length + 1;
    }
    const endOffset = startOffset + lines[targetIdx].length;

    grammarInput.focus();
    grammarInput.setSelectionRange(startOffset, endOffset);

    const lineHeight = 23;
    grammarInput.scrollTop = Math.max(0, targetIdx * lineHeight - 60);
    lineNumbers.scrollTop = grammarInput.scrollTop;
}

/**
 * Hiển thị danh sách lỗi cú pháp theo dòng mà vẫn giữ nguyên input người dùng.
 */
function showErrors(errors, title = "Phát hiện lỗi cú pháp") {
    window.CYKTableView?.reset();
    window.ParseTreeView?.reset();

    emptyResult.hidden = true;
    resultContent.hidden = true;
    errorPanel.hidden = false;

    errorSummaryTitle.textContent = title;
    errorCountBadge.textContent = `${errors.length} lỗi`;

    activeErrorLines = new Set();
    errorList.innerHTML = "";

    errors.forEach((err) => {
        if (err.line && err.line > 0) {
            activeErrorLines.add(err.line);
        }

        const li = document.createElement("li");
        li.className = "error-item";
        li.tabIndex = 0;
        li.setAttribute("role", "button");

        const meta = document.createElement("div");
        meta.className = "error-item-meta";

        const loc = document.createElement("span");
        loc.className = "error-location";
        loc.textContent =
            err.line && err.line > 0
                ? `Dòng ${err.line}${err.column ? `, Cột ${err.column}` : ""}`
                : "Lỗi chung";

        const rawCode = err.code || "ERROR";
        const code = document.createElement("span");
        code.className = "error-code";
        code.textContent = ERROR_CODE_LABELS[rawCode] || "Lỗi chưa xác định";
        code.title = rawCode;

        meta.appendChild(loc);
        meta.appendChild(code);
        li.appendChild(meta);

        const msg = document.createElement("p");
        msg.className = "error-message";
        msg.textContent = err.message || "Lỗi cú pháp không xác định.";
        li.appendChild(msg);

        if (err.content) {
            const snippet = document.createElement("p");
            snippet.className = "error-content-line";
            snippet.textContent = err.content;
            li.appendChild(snippet);
        }

        if (err.suggestion) {
            const sug = document.createElement("p");
            sug.className = "error-suggestion";
            sug.textContent = `Gợi ý: ${err.suggestion}`;
            li.appendChild(sug);
        }

        const activateErrorItem = () => {
            if (err.code === "EMPTY_WORD") {
                wordInput.focus();
            } else {
                focusGrammarLine(err.line);
            }
        };

        li.addEventListener("click", activateErrorItem);
        li.addEventListener("keydown", (event) => {
            if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                activateErrorItem();
            }
        });

        errorList.appendChild(li);
    });

    if (activeErrorLines.size > 0) {
        codeEditor.classList.add("has-error");
    }
    updateLineNumbers();
}

/**
 * Hiển thị kết quả parse (và CNF / CYK nếu có).
 */
function showSuccessResult(data, mode) {
    activeErrorLines = new Set();
    clearFieldErrors();
    updateLineNumbers();

    emptyResult.hidden = true;
    errorPanel.hidden = true;
    resultContent.hidden = false;

    const g = data.grammar;
    const useCnfMeta = (mode === "cnf" || mode === "cyk") && data.cnf_grammar;
    const metaGrammar = useCnfMeta ? data.cnf_grammar : g;
    const metaRuleCount =
        useCnfMeta && typeof data.cnf_production_count === "number"
            ? data.cnf_production_count
            : data.production_count;
    renderFormattedSymbols(metaStart, metaGrammar.start_symbol);
    metaVars.textContent = String(metaGrammar.variables.length);
    metaTerms.textContent = String(metaGrammar.terminals.length);
    metaRules.textContent = String(metaRuleCount);

    renderFormattedSymbols(
        grammarSymbols,
        `V = { ${g.variables.join(", ")} }  |  Σ = { ${g.terminals.join(", ")} }`,
    );
    renderFormattedSymbols(
        grammarOutput,
        data.formatted_rules.length > 0
            ? data.formatted_rules.join("\n")
            : "(Không có luật sinh)",
    );

    if (grammarAnalysis && grammarAnalysisList) {
        if (data.analysis && data.analysis.notes && data.analysis.notes.length > 0) {
            grammarAnalysis.hidden = false;
            grammarAnalysisList.innerHTML = "";
            data.analysis.notes.forEach((note) => {
                const li = document.createElement("li");
                renderFormattedSymbols(li, note);
                grammarAnalysisList.appendChild(li);
            });
        } else {
            grammarAnalysis.hidden = true;
            grammarAnalysisList.innerHTML = "";
        }
    }

    if (data.word) {
        const tokensDisplay =
            data.word_tokens.length > 0
                ? `[${data.word_tokens.join(", ")}] (độ dài n = ${data.word_tokens.length})`
                : "ε (chuỗi rỗng, độ dài n = 0)";
        wordOutput.textContent = `Chuỗi "${data.word}" được tách thành: ${tokensDisplay}`;
    } else {
        wordOutput.textContent = "(Chưa nhập chuỗi kiểm tra)";
    }

    if (data.unknown_word_tokens && data.unknown_word_tokens.length > 0) {
        wordWarning.hidden = false;
        wordWarning.textContent =
            `Cảnh báo: Chuỗi chứa ký hiệu chưa có trong Σ: ${data.unknown_word_tokens.join(", ")}.`;
    } else {
        wordWarning.hidden = true;
        wordWarning.textContent = "";
    }

    if (mode === "cnf" || mode === "cyk") {
        cnfCard.hidden = false;

        cnfStepsSummary.innerHTML = "";
        (data.steps || []).forEach((step) => {
            const detailsEl = document.createElement("details");
            detailsEl.className = "cnf-step-card";
            detailsEl.open = true;

            const summaryEl = document.createElement("summary");

            const titleSpan = document.createElement("span");
            titleSpan.className = "cnf-step-title";
            titleSpan.textContent = step.title;

            const badgeSpan = document.createElement("span");
            badgeSpan.className = step.changed
                ? "cnf-step-badge changed"
                : "cnf-step-badge unchanged";
            badgeSpan.textContent = step.changed
                ? `${step.rule_count_before} → ${step.rule_count_after} luật`
                : `Giữ nguyên (${step.rule_count_after} luật)`;

            summaryEl.appendChild(titleSpan);
            summaryEl.appendChild(badgeSpan);
            detailsEl.appendChild(summaryEl);

            const bodyDiv = document.createElement("div");
            bodyDiv.className = "cnf-step-body";

            if (step.details && step.details.length > 0) {
                const ul = document.createElement("ul");
                ul.className = "cnf-step-details";
                step.details.forEach((line) => {
                    const li = document.createElement("li");
                    renderFormattedSymbols(li, line);
                    ul.appendChild(li);
                });
                bodyDiv.appendChild(ul);
            }

            if (step.changed && step.formatted_rules && step.formatted_rules.length > 0) {
                const lbl = document.createElement("p");
                lbl.className = "cnf-step-grammar-label";
                lbl.textContent = "Văn phạm sau bước này:";
                bodyDiv.appendChild(lbl);

                const pre = document.createElement("pre");
                renderFormattedSymbols(pre, step.formatted_rules.join("\n"));
                bodyDiv.appendChild(pre);
            }

            detailsEl.appendChild(bodyDiv);
            cnfStepsSummary.appendChild(detailsEl);
        });

        renderFormattedSymbols(
            cnfOutput,
            data.cnf_formatted_rules && data.cnf_formatted_rules.length > 0
                ? data.cnf_formatted_rules.join("\n")
                : "(Văn phạm rỗng)",
        );
    } else {
        cnfCard.hidden = true;
    }

    if (mode === "cyk") {
        window.CYKTableView?.render(data);
        window.ParseTreeView?.render(data);
    } else {
        window.CYKTableView?.reset();
        window.ParseTreeView?.reset();
    }
}

/**
 * Validate bắt buộc phía client trước khi gọi API.
 */
function validateClientInputs(mode) {
    clearFieldErrors();
    let valid = true;

    const grammar = grammarInput.value.trim();
    const word = wordInput.value.trim();

    if (!grammar) {
        grammarFieldError.textContent = "Vui lòng nhập văn phạm CFG trước khi tiếp tục.";
        grammarFieldError.hidden = false;
        codeEditor.classList.add("has-error");
        valid = false;
    }

    if (mode === "cyk" && !word) {
        wordFieldError.textContent = "Vui lòng nhập chuỗi cần kiểm tra (hoặc nhập ε) để chạy CYK.";
        wordFieldError.hidden = false;
        wordInput.classList.add("has-error");
        valid = false;
    }

    return valid;
}

/**
 * Gửi yêu cầu tới API backend (/api/parse, /api/cnf, /api/cyk).
 */
async function submitAction(mode) {
    if (isBusy || !validateClientInputs(mode)) return;

    const endpointMap = { parse: "/api/parse", cnf: "/api/cnf", cyk: "/api/cyk" };
    const version = ++requestVersion;
    const controller = new AbortController();
    activeController = controller;
    window.CYKTableView?.reset();
    window.ParseTreeView?.reset();
    setBusyState(true);

    let timedOut = false;
    let phase = "network";
    const timeout = window.setTimeout(() => {
        timedOut = true;
        controller.abort();
    }, REQUEST_TIMEOUT_MS);
    try {
        const response = await fetch(endpointMap[mode], {
            signal: controller.signal,
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                grammar: grammarInput.value,
                start_symbol: startSymbolInput.value.trim() || null,
                word: wordInput.value,
            }),
        });
        phase = "response";
        const data = await response.json();
        if (version !== requestVersion) return;
        if (!data || typeof data !== "object" || Array.isArray(data) ||
            typeof data.success !== "boolean") {
            throw new Error("Phản hồi thiếu trạng thái xử lý.");
        }
        if (!response.ok || !data.success) {
            const errors = Array.isArray(data.errors) && data.errors.length ? data.errors : [{
                line: 0, column: 0, code: "REQUEST_ERROR",
                message: "Máy chủ không xử lý được yêu cầu. Vui lòng thử lại.",
            }];
            showErrors(errors, response.status >= 500 ? "Lỗi máy chủ" :
                response.status === 413 ? "Dữ liệu vượt giới hạn trình diễn" : "Dữ liệu chưa hợp lệ");
            return;
        }
        phase = "render";
        showSuccessResult(data, mode);
    } catch (error) {
        if (version !== requestVersion) return;
        if (error.name === "AbortError" && !timedOut) return;
        const code = timedOut ? "REQUEST_TIMEOUT" :
            phase === "network" ? "NETWORK_ERROR" : "SERVER_ERROR";
        const messages = {
            REQUEST_TIMEOUT: "Yêu cầu quá 30 giây. Hãy rút gọn dữ liệu rồi chạy lại.",
            NETWORK_ERROR: "Không thể kết nối tới máy chủ.",
            SERVER_ERROR: "Máy chủ trả về dữ liệu không hợp lệ hoặc thiếu thông tin.",
        };
        showErrors([{
            line: 0, column: 0, code, message: messages[code],
            suggestion: "Kiểm tra máy chủ, sửa dữ liệu hoặc thử lại; bạn không cần tải lại trang.",
        }], timedOut ? "Hết thời gian chờ" : "Không thể hoàn thành yêu cầu");
    } finally {
        window.clearTimeout(timeout);
        // Request cũ không được mở khóa nút hoặc xóa controller của request mới.
        if (version === requestVersion) {
            activeController = null;
            setBusyState(false);
        }
    }
}

/**
 * Chèn ký hiệu nhanh vào đúng vị trí con trỏ trong textarea.
 */
function insertAtCursor(text) {
    const start = grammarInput.selectionStart;
    const end = grammarInput.selectionEnd;
    const current = grammarInput.value;

    grammarInput.value = current.slice(0, start) + text + current.slice(end);
    const nextPos = start + text.length;
    grammarInput.focus();
    grammarInput.setSelectionRange(nextPos, nextPos);
    updateLineNumbers();
    markInputChanged();
}

/**
 * Nạp ví dụ mẫu đã chọn vào form.
 */
function loadSelectedExample() {
    const key = exampleSelect.value;
    const sample = EXAMPLES[key] || EXAMPLES.cyk_classic;

    grammarInput.value = sample.grammar;
    startSymbolInput.value = sample.startSymbol;
    wordInput.value = sample.word;

    activeErrorLines = new Set();
    clearFieldErrors();
    updateLineNumbers();
    markInputChanged();
    grammarInput.focus();
}

/* Event listeners */
grammarInput.addEventListener("input", () => {
    if (activeErrorLines.size > 0) {
        activeErrorLines = new Set();
        codeEditor.classList.remove("has-error");
    }
    grammarFieldError.hidden = true;
    updateLineNumbers();
    markInputChanged();
});

grammarInput.addEventListener("scroll", () => {
    lineNumbers.scrollTop = grammarInput.scrollTop;
});

startSymbolInput.addEventListener("input", () => {
    startFieldError.hidden = true;
    startSymbolInput.classList.remove("has-error");
    markInputChanged();
});

wordInput.addEventListener("input", () => {
    wordFieldError.hidden = true;
    wordInput.classList.remove("has-error");
    markInputChanged();
});

toolChips.forEach((chip) => {
    chip.addEventListener("click", () => {
        insertAtCursor(chip.dataset.insert || "");
    });
});

loadExampleButton.addEventListener("click", loadSelectedExample);

grammarForm.addEventListener("submit", (event) => {
    event.preventDefault();
    submitAction("parse");
});

cnfButton.addEventListener("click", () => {
    submitAction("cnf");
});

cykButton.addEventListener("click", () => {
    submitAction("cyk");
});

resetButton.addEventListener("click", () => {
    window.setTimeout(() => {
        showWaitingState();
        grammarInput.focus();
    }, 0);
});

updateLineNumbers();
showWaitingState();
