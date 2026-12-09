"use strict";

/**
 * Bộ ví dụ mẫu cho Input Panel (T10).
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
};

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
const resultStatus = document.querySelector("#result-status");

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
const cnfValidBadge = document.querySelector("#cnf-valid-badge");
const cnfStepsSummary = document.querySelector("#cnf-steps-summary");
const cnfOutput = document.querySelector("#cnf-output");

const cykCard = document.querySelector("#cyk-card");
const cykStatusMessage = document.querySelector("#cyk-status-message");

let activeErrorLines = new Set();
let isBusy = false;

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
function setBusyState(busy, label) {
    isBusy = busy;
    parseButton.disabled = busy;
    cnfButton.disabled = busy;
    cykButton.disabled = busy;
    loadExampleButton.disabled = busy;

    if (resultPanel) {
        resultPanel.setAttribute("aria-busy", busy ? "true" : "false");
    }

    if (busy) {
        setStatus("loading", label || "Đang xử lý...");
    }
}

/**
 * Cập nhật huy hiệu trạng thái bên góc phải.
 */
function setStatus(type, text) {
    resultStatus.textContent = text;
    resultStatus.classList.remove("waiting", "loading", "ready", "error");
    resultStatus.classList.add(type);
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
    if (!resultContent.hidden || !errorPanel.hidden) {
        resultContent.hidden = true;
        errorPanel.hidden = true;
        cnfCard.hidden = true;
        cykCard.hidden = true;
        emptyResult.hidden = false;
        setStatus("waiting", "Dữ liệu đã thay đổi — vui lòng chạy lại");
    }
}

/**
 * Đưa khu vực kết quả về trạng thái chờ dữ liệu.
 */
function showWaitingState() {
    activeErrorLines = new Set();
    clearFieldErrors();
    updateLineNumbers();

    emptyResult.hidden = false;
    errorPanel.hidden = true;
    resultContent.hidden = true;
    cnfCard.hidden = true;
    cykCard.hidden = true;

    setStatus("waiting", "Đang chờ dữ liệu");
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
    emptyResult.hidden = true;
    resultContent.hidden = true;
    errorPanel.hidden = false;

    setStatus("error", `Có ${errors.length} lỗi`);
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

        const code = document.createElement("span");
        code.className = "error-code";
        code.textContent = err.code || "ERROR";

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
    metaStart.textContent = g.start_symbol;
    metaVars.textContent = String(g.variables.length);
    metaTerms.textContent = String(g.terminals.length);
    metaRules.textContent = String(data.production_count);

    grammarSymbols.textContent =
        `V = { ${g.variables.join(", ")} }  |  Σ = { ${g.terminals.join(", ")} }`;
    grammarOutput.textContent =
        data.formatted_rules.length > 0
            ? data.formatted_rules.join("\n")
            : "(Không có luật sinh)";

    if (grammarAnalysis && grammarAnalysisList) {
        if (data.analysis && data.analysis.notes && data.analysis.notes.length > 0) {
            grammarAnalysis.hidden = false;
            grammarAnalysisList.innerHTML = "";
            data.analysis.notes.forEach((note) => {
                const li = document.createElement("li");
                li.textContent = note;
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
        cnfValidBadge.textContent = data.is_cnf
            ? `Đạt chuẩn CNF (${data.cnf_production_count} luật)`
            : "Chưa đạt CNF";
        cnfValidBadge.className = data.is_cnf
            ? "cnf-badge valid"
            : "cnf-badge invalid";

        cnfStepsSummary.innerHTML = "";
        (data.steps || []).forEach((step) => {
            const detailsEl = document.createElement("details");
            detailsEl.className = "cnf-step-card";
            if (step.changed) {
                detailsEl.open = true;
            }

            const summaryEl = document.createElement("summary");

            const titleSpan = document.createElement("span");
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
                    li.textContent = line;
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
                pre.textContent = step.formatted_rules.join("\n");
                bodyDiv.appendChild(pre);
            }

            detailsEl.appendChild(bodyDiv);
            cnfStepsSummary.appendChild(detailsEl);
        });

        cnfOutput.textContent =
            data.cnf_formatted_rules && data.cnf_formatted_rules.length > 0
                ? data.cnf_formatted_rules.join("\n")
                : "(Văn phạm rỗng)";
    } else {
        cnfCard.hidden = true;
    }

    if (mode === "cyk") {
        cykCard.hidden = false;
        cykStatusMessage.textContent =
            data.cyk_message || "Thuật toán CYK chưa được tích hợp ở T10.";
        if (data.unknown_word_tokens && data.unknown_word_tokens.length > 0) {
            setStatus("error", "Chuỗi chứa ký hiệu ngoài Σ");
        } else {
            setStatus("ready", "CYK chưa tích hợp (đã chuẩn bị CNF)");
        }
    } else if (mode === "cnf") {
        cykCard.hidden = true;
        setStatus("ready", "Đã chuẩn hóa CNF");
    } else {
        cykCard.hidden = true;
        setStatus("ready", "Parse hợp lệ");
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

    if (!valid) {
        setStatus("error", "Thiếu dữ liệu bắt buộc");
    }
    return valid;
}

/**
 * Gửi yêu cầu tới API backend (/api/parse, /api/cnf, /api/cyk).
 */
async function submitAction(mode) {
    if (isBusy) {
        return;
    }

    if (!validateClientInputs(mode)) {
        return;
    }

    const endpointMap = {
        parse: "/api/parse",
        cnf: "/api/cnf",
        cyk: "/api/cyk",
    };
    const loadingTextMap = {
        parse: "Đang phân tích CFG...",
        cnf: "Đang chuyển sang CNF...",
        cyk: "Đang chuẩn bị CYK...",
    };

    setBusyState(true, loadingTextMap[mode]);

    let response;
    try {
        response = await fetch(endpointMap[mode], {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                grammar: grammarInput.value,
                start_symbol: startSymbolInput.value.trim() || null,
                word: wordInput.value,
            }),
        });
    } catch (_networkError) {
        setBusyState(false);
        showErrors(
            [
                {
                    line: 0,
                    column: 0,
                    code: "NETWORK_ERROR",
                    message: "Không thể kết nối tới máy chủ backend.",
                    suggestion: "Kiểm tra lại Flask server (python run.py) rồi thử lại.",
                },
            ],
            "Lỗi kết nối",
        );
        return;
    }

    let data;
    try {
        data = await response.json();
    } catch (_parseError) {
        setBusyState(false);
        showErrors(
            [
                {
                    line: 0,
                    column: 0,
                    code: "SERVER_ERROR",
                    message: `Máy chủ trả về phản hồi không hợp lệ (HTTP ${response.status}).`,
                    suggestion: "Khởi động lại Flask server (python run.py) và tải lại trang bằng Ctrl+F5.",
                },
            ],
            "Lỗi máy chủ",
        );
        return;
    }

    setBusyState(false);

    if (!response.ok || !data.success) {
        showErrors(
            data.errors || [
                {
                    line: 0,
                    column: 0,
                    code: "REQUEST_ERROR",
                    message: "Không thể xử lý văn phạm.",
                },
            ],
        );
        return;
    }

    showSuccessResult(data, mode);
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
