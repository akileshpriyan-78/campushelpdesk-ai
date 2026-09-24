const API_URL = "http://127.0.0.1:8000/ask";

const chatMessages = document.getElementById("chatMessages");
const questionInput = document.getElementById("questionInput");
const sendButton = document.getElementById("sendButton");


function addUserMessage(question) {

    const message = document.createElement("div");

    message.className = "message user-message";

    message.innerHTML = `
        <div class="message-content">

            <div class="message-name">
                You
            </div>

            <div class="bubble">
                ${escapeHtml(question)}
            </div>

        </div>
    `;

    chatMessages.appendChild(message);

    scrollToBottom();
}


function addBotMessage(answer, sources = []) {

    const message = document.createElement("div");

    message.className = "message bot-message";

    let sourcesHtml = "";

    if (sources.length > 0) {

        sourcesHtml = `
            <div class="sources">

                <div class="sources-title">
                    Sources
                </div>

                <ul>
                    ${sources
                        .map(source => `<li>${escapeHtml(source)}</li>`)
                        .join("")}
                </ul>

            </div>
        `;
    }

    message.innerHTML = `
        <div class="avatar">
            🤖
        </div>

        <div class="message-content">

            <div class="message-name">
                Campus Helpdesk
            </div>

            <div class="bubble">
                ${escapeHtml(answer)}
            </div>

            ${sourcesHtml}

        </div>
    `;

    chatMessages.appendChild(message);

    scrollToBottom();
}


function addLoadingMessage() {

    const message = document.createElement("div");

    message.id = "loadingMessage";

    message.className = "message bot-message";

    message.innerHTML = `
        <div class="avatar">
            🤖
        </div>

        <div class="message-content">

            <div class="message-name">
                Campus Helpdesk
            </div>

            <div class="bubble">
                Thinking...
            </div>

        </div>
    `;

    chatMessages.appendChild(message);

    scrollToBottom();
}


function removeLoadingMessage() {

    const loadingMessage =
        document.getElementById("loadingMessage");

    if (loadingMessage) {
        loadingMessage.remove();
    }
}


async function askQuestion() {

    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    addUserMessage(question);

    questionInput.value = "";

    sendButton.disabled = true;

    addLoadingMessage();

    try {

        const response = await fetch(API_URL, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });


        if (!response.ok) {

            throw new Error(
                `Server returned ${response.status}`
            );

        }


        const data = await response.json();

        removeLoadingMessage();

        addBotMessage(
            data.answer,
            data.sources
        );


    } catch (error) {

        console.error(error);

        removeLoadingMessage();

        addBotMessage(
            "Unable to connect to the Campus Helpdesk server. Please make sure the FastAPI backend is running."
        );

    } finally {

        sendButton.disabled = false;

        questionInput.focus();
    }
}


function scrollToBottom() {

    chatMessages.scrollTop =
        chatMessages.scrollHeight;
}


function escapeHtml(text) {

    const div = document.createElement("div");

    div.textContent = text;

    return div.innerHTML;
}


/* Send button */

sendButton.addEventListener(
    "click",
    askQuestion
);


/* Keyboard */

questionInput.addEventListener(
    "keydown",
    function(event) {

        if (
            event.key === "Enter" &&
            !event.shiftKey
        ) {

            event.preventDefault();

            askQuestion();
        }

    }
);