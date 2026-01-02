function sendMessage() {
    const input = document.getElementById("user-input");
    const msg = input.value.trim();
    if (!msg) return;

    const box = document.getElementById("chat-box");
    box.innerHTML += `<div class="message user">${msg}</div>`;
    input.value = "";

    fetch("/api/chat/", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message: msg})
    })
    .then(r => r.json())
    .then(data => {
        box.innerHTML += `<div class="message bot">${data.reply}</div>`;
        box.scrollTop = box.scrollHeight;
    })
    .catch(() => {
        box.innerHTML += `<div class="message bot">⚠️ Server error.</div>`;
    });
}
