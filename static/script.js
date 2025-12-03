let conversation = [
    { role: "system", content: "You are a helpful assistant." }
];

function addMessage(text, sender) {
    let chatWindow = document.getElementById("chat-window");

    let bubble = document.createElement("div");
    bubble.classList.add("msg");
    bubble.classList.add(sender === "user" ? "user-msg" : "bot-msg");

    // Add message text
    bubble.innerHTML = text + `<span class="time">${new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}</span>`;

    chatWindow.appendChild(bubble);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function sendMessage() {
    let input = document.getElementById("chat-input");
    let text = input.value.trim();

    if (!text) return;

    // Show user message
    addMessage(text, "user");

    conversation.push({ role: "user", content: text });
    input.value = "";

    // Call backend
    let response = await fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ conversation })
    });

    let data = await response.json();
    let reply = data.reply;

    // Show bot message
    addMessage(reply, "bot");
    conversation.push({ role: "assistant", content: reply });
}
