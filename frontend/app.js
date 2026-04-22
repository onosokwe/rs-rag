const API = "http://localhost:8000";

async function uploadFile() {
    const fileInput = document.getElementById("fileInput");
    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    await fetch(`${API}/upload`, {
        method: "POST",
        body: formData
    });

    alert("Uploaded!");
}

async function sendQuery() {
    const query = document.getElementById("query").value;

    const res = await fetch(`${API}/chat?query=${encodeURIComponent(query)}`, {
        method: "POST"
    });

    const data = await res.json();

    const chatBox = document.getElementById("chatBox");

    chatBox.innerHTML += `<p><b>You:</b> ${query}</p>`;
    chatBox.innerHTML += `<p><b>Bot:</b> ${data.answer}</p>`;
}