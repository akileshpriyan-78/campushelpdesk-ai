const chatBox = document.getElementById("chatBox");

const questionInput = document.getElementById("questionInput");

const askButton = document.getElementById("askButton");


// Ask button

askButton.addEventListener("click", askQuestion);


// Press Enter

questionInput.addEventListener("keypress", function(event) {

    if (event.key === "Enter") {

        askQuestion();

    }

});


// Ask Question

function askQuestion() {

    const question = questionInput.value.trim();


    if (question === "") {

        return;

    }


    // Display user question

    addUserMessage(question);


    // Clear input

    questionInput.value = "";


    // Temporary response

    setTimeout(function() {

        addBotMessage(
            "This is a test response. RAG backend will be connected soon."
        );

    }, 500);

}


// Add user message

function addUserMessage(message) {

    const div = document.createElement("div");

    div.className = "message user-message";


    div.innerHTML = `

        <div class="avatar">
            👤
        </div>

        <div class="message-content">

            <p>${message}</p>

        </div>

    `;


    chatBox.appendChild(div);

    scrollToBottom();

}


// Add bot message

function addBotMessage(message) {

    const div = document.createElement("div");

    div.className = "message bot-message";


    div.innerHTML = `

        <div class="avatar">
            🤖
        </div>

        <div class="message-content">

            <strong>
                Campus Helpdesk
            </strong>

            <p>
                ${message}
            </p>

        </div>

    `;


    chatBox.appendChild(div);

    scrollToBottom();

}


// Suggested question

function setQuestion(question) {

    questionInput.value = question;

    questionInput.focus();

}


// Scroll chat

function scrollToBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}