/**
 * Agridom AI Knowledge Module
 * Pre-processed sales assets and synthesis logic for unique email generation.
 */

const AI_KNOWLEDGE = {
    // 1. HOOKS (Opening Statements from 01-04)
    hooks: [
        "With rising input costs and increasing pressure to apply products accurately, many farms are rethinking how spraying is done.",
        "Between weather shifts, input prices, and tight planting windows, farm management today requires quicker decisions than ever before.",
        "Many agricultural leaders we speak with are focusing on how to maintain yields while reducing labor dependency.",
        "I was reviewing some of our recent results with drone-assisted scouting and thought of the operations at {{company}}.",
        "When timing matters most during peak season, having real-time visibility across every hectare is becoming a necessity.",
        "I'll keep this straightforward—we're seeing significant efficiency gains in drone-based crop management."
    ],

    // 2. VALUE PROPOSITIONS (Core benefits from 01-04)
    valueProps: [
        "Our drones are purpose-built for precision. They help apply inputs evenly, efficiently, and with far less waste compared to traditional methods.",
        "This system allows operators to cover more hectares per hour while maintaining consistent application rates and reducing soil compaction.",
        "It’s a practical tool designed to fit into your existing workflow—no major changes, just better information and execution.",
        "By spotting crop stress earlier and applying treatments precisely, farmers are reducing chemical loss and protecting their harvest potential.",
        "The technology provides clearer visibility, helping you detect early signs of nutrient deficiency or pest pressure before they impact your bottom line.",
        "Specifically designed for Philippine agricultural conditions, these drones offer reliability when traditional equipment can't reach certain areas."
    ],

    // 3. CTAs (Closing calls to action)
    ctas: [
        "If you'd like to see whether this fits your operation, I'd be happy to walk you through the specifications.",
        "Would you be open to a quick chat later this week to see how this tech can benefit {{company}}?",
        "If this is something you'd like to explore further, just let me know and I'll share the specific pricing options.",
        "I'd be glad to provide detailed specifications or output rates if you're interested.",
        "Are you around for a 10-minute discovery call sometime this week?",
        "I'd love to hear your thoughts on how this could streamline your daily crop health management."
    ],

    // 4. DRONE DATA (From 05_full_drone_list.txt)
    drones: [
        { model: "XAG P100 Pro", use: "spraying and spreading", capacity: "50L", efficiency: "up to 28 hectares/hour" },
        { model: "DJI Agras T40", use: "spraying/spreading", capacity: "40L/50kg", efficiency: "high performance" },
        { model: "XAG V40", use: "tilting twin-rotor spraying", capacity: "20L", efficiency: "compact and agile" }
    ],

    /**
     * Synthesizes a unique email by mixing components.
     * Prevents repetition by randomized selection from pre-processed arrays.
     */
    synthesizeEmail: function (leadName, company, droneModel) {
        const hook = this.hooks[Math.floor(Math.random() * this.hooks.length)];
        const prop = this.valueProps[Math.floor(Math.random() * this.valueProps.length)];
        const cta = this.ctas[Math.floor(Math.random() * this.ctas.length)];

        const firstName = leadName ? leadName.split(' ')[0] : "there";
        const subject = `Optimizing ${company || 'your farm'}'s operations with Agridom`;

        let body = `Hi ${firstName},\n\n`;
        body += `${hook.replace(/{{company}}/g, company || 'your farm')}\n\n`;
        body += `${prop.replace(/{{Drone Model Name}}/g, droneModel || 'our latest systems')}\n\n`;
        body += `${cta.replace(/{{company}}/g, company || 'your farm')}\n\n`;
        body += `Best regards,\nAGD - Agridom AI Team`;

        return {
            subject: subject,
            body: body
        };
    }
};

if (typeof module !== 'undefined' && module.exports) {
    module.exports = AI_KNOWLEDGE;
} else if (typeof window !== 'undefined') {
    window.AI_KNOWLEDGE = AI_KNOWLEDGE;
}
