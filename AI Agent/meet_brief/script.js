async function generateBrief() {
  const input = document.getElementById("meetingInput").value;
  const output = document.getElementById("output");

  if (!input.trim()) {
    alert("Please paste meeting notes first");
    return;
  }

  output.textContent = "Generating summary...";

  try {
    const response = await fetch("http://localhost:11434/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "phi3:mini",
        prompt: `
You are a professional AI meeting assistant.

Tasks:
1. Extract key discussion points (bullets)
2. List decisions made
3. Extract action items (task + owner if mentioned)
4. Write a short executive summary (max 4 lines)

Meeting content:
${input}
`,
        stream: false
      })
    });

    const data = await response.json();
    output.textContent = data.response;

  } catch (err) {
    output.textContent = "Error connecting to Ollama. Make sure it is running.";
    console.error(err);
  }
}
