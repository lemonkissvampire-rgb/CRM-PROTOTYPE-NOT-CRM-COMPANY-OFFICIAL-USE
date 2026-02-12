/**
 * AI ASSETS MODULE
 * Pre-processed atomic fragments from 01-05 training files.
 * Designed for hyper-unique outreach synthesis.
 */

const AI_ASSETS = {
    hooks: [
        "I was reviewing some of our recent results with drone-assisted scouting and thought of your operations.",
        "With tight planting windows and the constant pressure to manage input costs, many farmers are looking for ways to gain better visibility across their fields.",
        "With rising input costs and increasing pressure to apply products accurately, many farms are rethinking how spraying is done—especially during peak periods when timing matters most.",
        "I'll keep this straightforward.",
        "Between weather shifts, input prices, and tight planting and spraying windows, farm management today requires quicker and more informed decisions than ever before.",
        "At Agridom, we currently offer a full range of agriculture drones designed for crop monitoring and precision spraying."
    ],
    value_props: [
        "We help operations like yours integrate XAG precision drones to detect early signs of nutrient deficiency or pest pressure before they impact your yield.",
        "These systems are designed to fit into your existing workflow, provide real-time data, and help you make quicker management decisions when timing matters most.",
        "Our systems are purpose-built for precision agricultural spraying, designed to help farms apply inputs evenly, efficiently, and with far less waste compared to traditional methods.",
        "This technology allows operators to cover more hectares per hour while maintaining consistent application rates, reducing overspray and chemical loss.",
        "Since spraying is done from the air, there’s no heavy equipment passing through fields, which significantly reduces soil compaction during sensitive growth stages.",
        "Better spraying control supports healthier crops, stronger stands, and more predictable results at harvest.",
        "We help farms improve crop monitoring and spraying accuracy using advanced drone technology.",
        "Farmers use our systems to spot crop stress earlier, apply inputs more precisely, and reduce wasted time and chemicals in the field.",
        "Operations are turning to drone technology not to complicate things, but to gain clearer visibility across their fields.",
        "Our drones help farmers monitor crop health in minutes and apply treatments evenly—even in areas that are difficult to reach with traditional equipment.",
        "These systems help farmers improve crop performance by providing better field visibility and faster response to developing issues."
    ],
    proof_points: [
        "Available models include the DJI Agras T10, T20, T25, T30, and the flagship T40 for high-capacity work.",
        "For detailed crop analysis, we also offer the DJI Mavic 3 and Phantom 4 Multispectral systems.",
        "Each model serves a specific role—from detailed crop analysis to high-capacity spraying—matching the right solution to your acreage.",
        "The XAG P100 Pro covers up to 28 hectares per hour, providing massive efficiency gains during peak season."
    ],
    ctas: [
        "If you’re open to it, I’d love to share some specific data on how this is helping similar farms in your region.",
        "Are you around for a quick 10-minute chat sometime this week?",
        "If you’d like detailed specifications, output rates, or pricing options, I’d be glad to provide them.",
        "If this is something you’d like to explore further, just let me know and I’ll share the details.",
        "If you’d like to see whether this tool fits your operation, I’d be happy to walk you through the options.",
        "If you’d like guidance on selecting the right model for your farm, we’d be glad to assist."
    ],
    signoffs: [
        "Best regards,",
        "Kind regards,",
        "Best,",
        "Cheers,",
        "Talk soon,"
    ]
};

/**
 * Stateful Synthesis Engine (Anti-Echo)
 */
class OutreachSynthesis {
    constructor() {
        this.usedFragments = new Set();
    }

    /**
     * Get a random fragment from a category that hasn't been used yet.
     * If all are used, reset historical memory for that category.
     */
    getUniqueFragment(category) {
        const pool = AI_ASSETS[category];
        const available = pool.filter(f => !this.usedFragments.has(f));

        if (available.length === 0) {
            // All fragments used, purge from set to allow reuse
            pool.forEach(f => this.usedFragments.delete(f));
            return pool[Math.floor(Math.random() * pool.length)];
        }

        const selected = available[Math.floor(Math.random() * available.length)];
        this.usedFragments.add(selected);
        return selected;
    }

    /**
     * Synthesize a complete email
     */
    generateEmail(leadName, companyName, droneModel = "priority drone") {
        const hook = this.getUniqueFragment('hooks');
        const prop = this.getUniqueFragment('value_props');
        const proof = this.getUniqueFragment('proof_points');
        const cta = this.getUniqueFragment('ctas');
        const signoff = this.getUniqueFragment('signoffs');

        const first_name = leadName.split(' ')[0];

        let body = `Hi ${first_name},\n\n`;
        body += `${hook.replace("your operations", companyName + "'s operations")}\n\n`;
        body += `${prop.replace("{{Drone Model Name}}", droneModel)}\n\n`;
        body += `${proof.replace("{{Drone Model Name}}", droneModel)}\n\n`;
        body += `${cta}\n\n`;
        body += `${signoff}\nAGD - Agridom AI Team`;

        return body;
    }
}

// Export for browser use
if (typeof window !== 'undefined') {
    window.AI_ASSETS = AI_ASSETS;
    window.OutreachSynthesis = OutreachSynthesis;
    window.outreachEngine = new OutreachSynthesis();
}
