// =====================================================
// Lemon AI Client – Llama-3.2-1B-Instruct-GGUF
// Reads window.allLeads and window.allSales
// =====================================================

window.LEMON_AI_ENDPOINT = "http://localhost:8000/api/generate";
window.LEMON_MODEL = "Llama-3.2-1B-Instruct-GGUF";

// Main Lemon AI query function
async function queryLemonAI(userInstruction) {
    const leads = Array.isArray(window.allLeads) ? window.allLeads : [];
    const sales = Array.isArray(window.allSales) ? window.allSales : [];

    const prompt = `
You are a CRM AI assistant.

LEADS (JSON):
${JSON.stringify(leads, null, 2)}

SALES (JSON):
${JSON.stringify(sales, null, 2)}

TASK:
${userInstruction}

Rules:
- Use only the data provided
- Be concise and actionable
- If data is missing, say so clearly
`;

    const response = await fetch(window.LEMON_AI_ENDPOINT, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            model: window.LEMON_MODEL,
            prompt: prompt,
            stream: false
        })
    });

    if (!response.ok) {
        throw new Error(`Lemon AI error: ${response.status}`);
    }

    const data = await response.json();
    return data.response || data.text || "";
}

// Public helper you can call anywhere
window.askLemonAI = async function (instruction) {
    try {
        const reply = await queryLemonAI(instruction);
        console.log("🍋 Lemon AI Reply:", reply);
        return reply;
    } catch (err) {
        console.error("🍋 Lemon AI Failed:", err);
        return null;
    }
};
