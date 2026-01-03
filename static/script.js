let conversation = [{ role: "system", content: "You are a helpful assistant." }];

function getTime() {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function autoScroll() {
  let chat = document.getElementById("chat-window");
  chat.scrollTop = chat.scrollHeight;
}

function addMessage(text, who, ticks="") {
  let div = document.createElement("div");
  div.className = "msg " + (who === "user" ? "user-msg" : "bot-msg");

  div.innerHTML = `
    <div>${text}</div>
    <div class="msg-meta">
      <span>${getTime()}</span> ${ticks}
    </div>
  `;

  document.getElementById("chat-window").appendChild(div);
  autoScroll();
}

async function sendMessage() {
  let input = document.getElementById("chat-input");
  let msg = input.value.trim();
  if (!msg) return;

  addMessage(msg, "user", "✓");
  conversation.push({ role: "user", content: msg });
  input.value = "";

  let res = await fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      conversation,
      rag_enabled: document.getElementById("ragToggle").checked
    })
  });

  let data = await res.json();

  addMessage(data.reply + "\n\nSource: " + data.source, "bot");

  let metas = document.querySelectorAll(".user-msg .msg-meta");
  metas[metas.length - 1].innerHTML = `<span>${getTime()}</span> ✓✓`;

  conversation.push({ role: "assistant", content: data.reply });
}

async function uploadFile() {
  let f = document.getElementById("fileInput").files[0];
  if (!f) return;
  let fd = new FormData();
  fd.append("file", f);
  await fetch("/upload", { method: "POST", body: fd });
  alert("File uploaded & indexed");
}

function toggleDark() {
  document.body.classList.toggle("dark");
}
