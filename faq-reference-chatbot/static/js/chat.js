document.addEventListener("DOMContentLoaded", function () {
    const chatContainer = document.getElementById("chat-container");
    if (!chatContainer) return;

    const messagesEl = document.getElementById("chat-messages");
    const chatForm = document.getElementById("chat-form");
    const chatInput = document.getElementById("chat-input");
    const sendBtn = document.getElementById("send-btn");
    const apiUrl = chatContainer.dataset.apiUrl;

    function getCsrfToken() {
        const input = document.querySelector("[name=csrfmiddlewaretoken]");
        return input ? input.value : "";
    }

    function appendMessage(text, type, meta) {
        const wrapper = document.createElement("div");
        wrapper.className = "message " + type + "-message";

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";
        bubble.textContent = text;
        wrapper.appendChild(bubble);

        if (meta) {
            const info = document.createElement("div");
            info.className = "match-info";
            info.textContent = meta;
            wrapper.appendChild(info);
        }

        messagesEl.appendChild(wrapper);
        messagesEl.scrollTop = messagesEl.scrollHeight;
        return wrapper;
    }

    function showTypingIndicator() {
        const wrapper = document.createElement("div");
        wrapper.className = "message bot-message typing-indicator";
        wrapper.id = "typing-indicator";
        wrapper.innerHTML =
            '<div class="message-bubble"><span></span><span></span><span></span></div>';
        messagesEl.appendChild(wrapper);
        messagesEl.scrollTop = messagesEl.scrollHeight;
    }

    function hideTypingIndicator() {
        const indicator = document.getElementById("typing-indicator");
        if (indicator) indicator.remove();
    }

    async function sendQuestion(question) {
        sendBtn.disabled = true;

        appendMessage(question, "user");
        showTypingIndicator();

        try {
            const response = await fetch(apiUrl, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken": getCsrfToken(),
                },
                body: JSON.stringify({ question: question }),
            });

            hideTypingIndicator();

            if (!response.ok) {
                const errorData = await response.json().catch(function () {
                    return {};
                });
                appendMessage(
                    errorData.error || "Something went wrong. Please try again.",
                    "bot"
                );
                return;
            }

            const data = await response.json();
            let meta = null;

            if (data.matched && data.matched_question) {
                const scorePercent = Math.round(data.score * 100);
                meta = "Matched: \"" + data.matched_question + "\" (" + scorePercent + "% similarity)";
            } else if (data.score !== undefined) {
                meta = "No close match found (" + Math.round(data.score * 100) + "% similarity)";
            }

            appendMessage(data.answer, "bot", meta);
        } catch (err) {
            hideTypingIndicator();
            appendMessage("Network error. Please check your connection and try again.", "bot");
        } finally {
            sendBtn.disabled = false;
            chatInput.focus();
        }
    }

    chatForm.addEventListener("submit", function (e) {
        e.preventDefault();
        const question = chatInput.value.trim();
        if (!question) return;
        chatInput.value = "";
        sendQuestion(question);
    });

    chatInput.focus();
});
