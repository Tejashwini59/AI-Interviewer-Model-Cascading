async function sendMessage() {

    const input = document.getElementById("message");
    const message = input.value.trim();

    if (message === "") return;

    const chat = document.getElementById("chat-box");

    // Display user message
    chat.innerHTML += `
        <div class="user">
            <b>You:</b> ${message}
        </div>
    `;

    input.value = "";

    try {

        const response = await fetch("http://127.0.0.1:5000/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        // Check for backend errors
        if (!response.ok) {
            chat.innerHTML += `
                <div class="bot">
                    <b>Error:</b> ${data.error}
                </div>
            `;
            return;
        }

        // Display AI response
        chat.innerHTML += `
            <div class="bot">
                <b>AI:</b> ${data.answer}
                <br><br>

                <span class="model">
                    <b>Model Used:</b> ${data.model}
                </span>
                <br>

                <span class="type">
                    <b>Question Type:</b> ${data.question_type}
                </span>
                <br>

                <span class="time">
                    <b>Response Time:</b> ${data.response_time}
                </span>
            </div>
        `;

        chat.scrollTop = chat.scrollHeight;

    } catch (error) {

        chat.innerHTML += `
            <div class="bot">
                <b>Error:</b> Unable to connect to the backend.
            </div>
        `;

        console.error(error);
    }
}
