async function generateFollowUp() {
  const recipient = document.getElementById("recipient").value;
  const context = document.getElementById("context").value;
  const tone = document.getElementById("tone").value;
  const output = document.getElementById("output");

  if (!context.trim()) {
    alert("Please provide the context");
    return;
  }

  output.textContent = "Generating follow-up email...";

  try {
    const response = await fetch("http://localhost:11434/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        model: "phi3:mini",
        prompt: `
You are a professional communication assistant.

Write a follow-up email using the information below.

Rules:
- Be professional and confident
- Do not sound desperate
- Do not invent information
- Match the requested tone
- Keep it concise

Recipient type: ${recipient}
Context: ${context}
Tone: ${tone}
`,
        stream: false
      })
    });

    const data = await response.json();
    output.textContent = data.response;

  } catch (error) {
    output.textContent = "Error connecting to local AI. Make sure Ollama is running.";
    console.error(error);
  }
}
