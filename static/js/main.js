const cmdInput = document.getElementById("cmdInput");
const outputDiv = document.getElementById("output");

cmdInput.addEventListener("keydown", async (e) => {
    if (e.key === "Enter") {
        const text = cmdInput.value.trim();
        if (!text) return;

        // Display typed command
        outputDiv.innerHTML += `$ ${text}\n`;

        let endpoint = "/run"; // default normal command
        if (!text.match(/^(ls|cd|pwd|mkdir|rm|cp|mv|touch|cat|echo|head|tail|find|tree|date|cpu|memory|ps|clear|help)/i)) {
            endpoint = "/nl-command"; // use ChatGPT for NL
        }

        try {
            const res = await fetch(endpoint, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(endpoint === "/run" ? { command: text } : { text })
            });
            const data = await res.json();
            outputDiv.innerHTML += `${data.output}\n`;
        } catch (err) {
            outputDiv.innerHTML += `Error: ${err}\n`;
        }

        cmdInput.value = "";
        outputDiv.scrollTop = outputDiv.scrollHeight;
    }
});
