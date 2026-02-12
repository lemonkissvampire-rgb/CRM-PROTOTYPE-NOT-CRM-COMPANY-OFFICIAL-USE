#!/usr/bin/env python3
"""
Flask-based AI Server for CRM Application
Features:
- OpenAI-compatible API endpoint
- Pandas-based data loading (Leads & Sales)
- CORS support
- Atomic Synthesis & Chat Memory
"""

import os
import json
import csv
import re
import random
from datetime import datetime
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --- Configuration & Constants ---
PORT = 8001
MEMORY_FILE = 'chat_memory.csv'
LEADS_FILE = 'Leads Database to CSV - Download Leads Database to CSV.csv'
PITCH_FILE = 'Ag-Drone Sales Pitch - Humanizing Ag-Drone Sales Pitch.csv'
DIALOGS_FILE = 'dialogs.txt'

# --- Memory Management ---
class ChatMemory:
    def __init__(self):
        self.filename = MEMORY_FILE
        self.conversations = []
        self.dialogs = {}
        self.leads_data = []      # List of dicts
        self.sales_pitches = []   # List of dicts
        
        self.load_memory()
        self.load_training_data()
        self.load_data_with_pandas()

    def load_memory(self):
        """Load past conversations from CSV"""
        if os.path.exists(self.filename):
            try:
                # We can use pandas here too for consistency, or keep standard csv for simple append
                # keeping csv for now to match the append logic easily, or switch to pandas?
                # Let's stick to standard csv for the memory file as it is a log file.
                with open(self.filename, 'r', encoding='utf-8', newline='') as f:
                    reader = csv.DictReader(f)
                    self.conversations = list(reader)
                print(f"Loaded {len(self.conversations)} conversations.")
            except Exception as e:
                print(f"Error loading memory: {e}")
                self.conversations = []
        else:
            self.create_memory_file()

    def create_memory_file(self):
        try:
            with open(self.filename, 'w', encoding='utf-8', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(['timestamp', 'user_query', 'ai_response', 'query_type', 'lead_mentioned'])
            print(f"Created memory file: {self.filename}")
        except Exception as e:
            print(f"Error creating memory file: {e}")

    def load_training_data(self):
        """Load dialogs.txt"""
        if os.path.exists(DIALOGS_FILE):
            try:
                count = 0
                with open(DIALOGS_FILE, 'r', encoding='utf-8') as f:
                    for line in f:
                        if '\t' in line:
                            parts = line.split('\t')
                            if len(parts) >= 2:
                                q = parts[0].strip().lower()
                                a = parts[1].strip()
                                self.dialogs[q] = a
                                count += 1
                print(f"Trained with {count} dialog patterns.")
            except Exception as e:
                print(f"Error loading dialogs: {e}")

    def load_data_with_pandas(self):
        """Load Leads and Sales data using Pandas"""
        # Load Leads
        if os.path.exists(LEADS_FILE):
            try:
                df_leads = pd.read_csv(LEADS_FILE)
                # Convert to list of dicts for compatibility with existing logic
                # ensuring nan values are handled gracefully
                self.leads_data = df_leads.fillna('').to_dict(orient='records')
                print(f"Loaded {len(self.leads_data)} leads via Pandas.")
            except Exception as e:
                print(f"Error loading leads with Pandas: {e}")
        
        # Load Sales/Pitch Data
        if os.path.exists(PITCH_FILE):
            try:
                df_pitch = pd.read_csv(PITCH_FILE)
                self.sales_pitches = df_pitch.fillna('').to_dict(orient='records')
                print(f"Loaded {len(self.sales_pitches)} pitches via Pandas.")
            except Exception as e:
                print(f"Error loading pitches with Pandas: {e}")

    def clean_query(self, query):
        if not query: return ""
        # Remove [CUSTOMER INQUIRY] tags
        if "[CUSTOMER INQUIRY]" in query:
            try:
                part = query.split("[CUSTOMER INQUIRY]")[-1]
                if "Assistant Response" in part:
                    part = part.split("Assistant Response")[0]
                return part.strip()
            except: pass
        if "[DATA PREVIEW]" in query:
            try:
                parts = query.split("[DATA PREVIEW]")
                for p in reversed(parts):
                    if len(p.strip()) > 0 and "{" not in p and "[" not in p:
                        return p.strip()
            except: pass
        return query.strip()

    def save_conversation(self, user_query, ai_response, query_type='general', lead_mentioned=''):
        try:
            cleaned_query = self.clean_query(user_query)
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            with open(self.filename, 'a', encoding='utf-8', newline='') as f:
                writer = csv.writer(f)
                writer.writerow([timestamp, cleaned_query, ai_response, query_type, lead_mentioned])
            
            self.conversations.append({
                'timestamp': timestamp,
                'user_query': cleaned_query,
                'ai_response': ai_response,
                'query_type': query_type,
                'lead_mentioned': lead_mentioned
            })
        except Exception as e:
            print(f"Error saving conversation: {e}")

# Initialize Global Memory
memory = ChatMemory()

# --- Atomic Synthesis Engine ---
class AtomicSynthesis:
    def __init__(self):
        self.used_fragments = set()
        self.category_index = 0
        self.city_index = 0
        
        self.categories = [
            "Pilot Training", "Field Scouting", "Pro-Scouting",
            "Crop Mapping", "Spray Drones", "Industrial / Heavy Lift"
        ]
        self.cities = ["Davao", "Bacolod", "General Santos", "Isabela", "Bukidnon"]
        
        self.inventory = [
            {"model": "DJI Mini 4 Pro", "category": "Field Scouting", "price": "₱38,000", "use_case": "Small Farm (<10ha)", "benefit": "Fast Field Scouting"},
            {"model": "Skydio X10", "category": "Spray Drones", "price": "₱750,000", "use_case": "Large Plantation (50+ ha)", "benefit": "Precision Ag Spraying"},
            {"model": "DJI Air 3S", "category": "Pro-Scouting", "price": "₱55,000", "use_case": "Small Farm (<10ha)", "benefit": "Enhanced Scouting Visibility"},
            {"model": "Autel Evo Lite+", "category": "Pro-Scouting", "price": "₱62,500", "use_case": "Small Farm (<10ha)", "benefit": "Pro-Level Imaging"},
            {"model": "DJI Neo", "category": "Pilot Training", "price": "₱10,000", "use_case": "Training / Schools", "benefit": "Entry-Level Pilot Skills"},
            {"model": "DJI Matrice 350", "category": "Spray Drones", "price": "₱625,000", "use_case": "Large Plantation (50+ ha)", "benefit": "Industrial-Grade Spraying"},
            {"model": "Potensic Atom", "category": "Pilot Training", "price": "₱15,000", "use_case": "Training / Schools", "benefit": "Practical Training Tool"},
            {"model": "Parrot Anafi USA", "category": "Inspection", "price": "₱350,000", "use_case": "Mid-Large Farm (10–50ha)", "benefit": "Secure Inspection & Mapping"},
            {"model": "DJI Mavic 3 Pro", "category": "Crop Mapping", "price": "₱110,000", "use_case": "Mid-Large Farm (10–50ha)", "benefit": "Precision Crop Mapping"},
            {"model": "Freefly Alta X", "category": "Industrial / Heavy Lift", "price": "₱910,000", "use_case": "Large Plantation (50+ ha)", "benefit": "Heavy-Lift Industrial Ops"}
        ]
        
        self.assets = {
            "openings": [
                "Agricultural leaders in {city} are rapidly shifting toward digital-first management to stay ahead of seasonal shifts.",
                "Recent data from the {city} region suggests a strong trend toward automated crop monitoring to combat rising input costs.",
                "Many successful operations in {city} are now leveraging social proof from neighbors who have transitioned to precision drone technology.",
                "I've been tracking regional adoption trends in {city}, and the efficiency gains from drone technology are becoming hard to ignore.",
                "We're seeing a significant increase in precision tool adoption among {city} farming communities looking for more predictable yields."
            ],
            "pain_points": [
                "Manual scouting delays often lead to late detection of crop stress.",
                "Significant chemical waste is a major drain on farm profitability.",
                "The ongoing labor shortage makes manual field work increasingly difficult to manage.",
                "Uneven spray application consistently impacts the final harvest quality.",
                "Traditional methods often result in low visibility across thousands of hectares.",
                "Slow field data bottlenecks critical decision-making during peak season.",
                "Inaccurate forecasting leads to missed market opportunities and waste."
            ],
            "roi_metrics": [
                "30% reduction in chemical spend through precision placement.",
                "Cover up to 50 hectares per day with a single operator—slashing labor costs.",
                "Detect nutrient deficiencies 10 days earlier than manual scouting for yield protection.",
                "Zero soil compaction since monitoring and spraying are done from the air.",
                "Real-time field visibility allows for data-driven harvesting schedules.",
                "60% faster application rates compared to manual or tractor-based methods."
            ],
            "ctas": [
                "Would you be open to a quick 10-minute demo of how this fits into your current system?",
                "I'd be glad to send over a full ROI breakdown specific to your hectares.",
                "Could we schedule a brief call to discuss your current scouting and spraying setup?",
                "If you're interested, I can provide a detailed comparison of this model vs manual methods.",
                "I'd love to hear your thoughts on how your team currently manages large-scale field monitoring."
            ]
        }

    def get_sequential_city(self):
        city = self.cities[self.city_index]
        self.city_index = (self.city_index + 1) % len(self.cities)
        return city

    def get_sequential_category(self):
        cat = self.categories[self.category_index]
        self.category_index = (self.category_index + 1) % len(self.categories)
        return cat

    def get_model_for_category(self, category):
        matches = [m for m in self.inventory if m['category'] == category]
        if not matches:
            if "Spray" in category: matches = [m for m in self.inventory if m['category'] == "Spray Drones"]
            else: matches = self.inventory
        return random.choice(matches)

    def get_fragments_for_structure(self):
        p_points = random.sample(self.assets['pain_points'], random.randint(2, 3))
        roi = random.sample(self.assets['roi_metrics'], 3)
        opening = random.choice(self.assets['openings'])
        cta = random.choice(self.assets['ctas'])
        return {"opening": opening, "pain_points": p_points, "roi": roi, "cta": cta}

generator = AtomicSynthesis()

# --- AI Logic ---
def clean_ai_response(text):
    if not text: return ""
    text = re.sub(r'"output":\s*"', '', text)
    text = re.sub(r'"response":\s*"', '', text)
    if text.startswith('{') and text.endswith('}'): text = text[1:-1]
    text = text.replace('\\"', '"')
    text = re.sub(r'Assistant Response: ', '', text)
    text = re.sub(r'System: ', '', text)
    return text.strip()

def generate_personalized_outreach(cleaned_message):
    msg_lower = cleaned_message.lower()
    
    # 1. Match Lead
    lead_info = None
    for lead in memory.leads_data:
        # Check name or company
        name_match = str(lead.get('name', '')).lower() in msg_lower
        company_match = str(lead.get('company', '')).lower() in msg_lower and len(str(lead.get('company', ''))) > 3
        if name_match or company_match:
            lead_info = lead
            break
            
    lead_name = lead_info['name'] if lead_info else "valued partner"
    company = lead_info['company'] if lead_info else "your farm"
    first_name = lead_name.split()[0] if ' ' in lead_name else lead_name
    
    # 2. Rotation
    city = generator.get_sequential_city()
    category = generator.get_sequential_category()
    drone = generator.get_model_for_category(category)
    fragments = generator.get_fragments_for_structure()
    
    # 3. Synthesize
    subject = f"{city} {category} Implementation: Protecting {company} Yields"
    
    body = [
        f"Subject: {subject}",
        "",
        f"Hi {first_name},",
        "",
        fragments['opening'].format(city=city),
        "",
        "Through our discussions with similar operations, a few recurring challenges stand out:",
        "\n".join([f"- {p}" for p in fragments['pain_points']]),
        "",
        f"To address these specifically for {company}, I recommend the {drone['model']} ({drone['category']}) priced at {drone['price']}.",
        f"This model is ideal for {drone['use_case']} because of its {drone['benefit']}.",
        "",
        "Based on operational data, here is the measurable ROI you can expect:",
        "\n".join([f"• {r}" for r in fragments['roi']]),
        "",
        fragments['cta'],
        "",
        "Best regards,",
        "AGD - Agridom Sales AI Specialist"
    ]
    return "\n".join(body)

def generate_response(user_message):
    cleaned_message = memory.clean_query(user_message)
    message_lower = cleaned_message.lower().strip()
    
    # 1. Detect Outreach
    outreach_identifiers = ['email', 'sms', 'text', 'outreach', 'message', 'draft', 'write', 'create', 'cold']
    is_outreach = any(keyword in message_lower for keyword in outreach_identifiers)
    
    if is_outreach or ('for ' in message_lower and len(message_lower.split()) <= 5):
        return generate_personalized_outreach(cleaned_message)

    # 2. Match Dialogs
    if message_lower in memory.dialogs:
        raw_fact = memory.dialogs[message_lower]
        return f"Understood. {raw_fact} How else can I help?"
    
    # 3. Lead Lookups (Hardcoded fallback + dynamic search)
    if 'shiv' in message_lower: # Example specific check similar to original
        return "Shiv Roy is a high-value lead. Would you like me to draft an email?"
        
    return "I'm your Agridom AI. I can generate unique outreach emails for your leads, lookup drone models, or answer CRM questions. What's on your mind?"

# --- Flask Routes ---
@app.route('/v1/chat/completions', methods=['POST'])
def chat_completions():
    try:
        data = request.json
        messages = data.get('messages', [])
        user_message = ""
        for msg in messages:
            if msg.get('role') == 'user':
                user_message = msg.get('content', '')
        
        response_text = generate_response(user_message)
        response_text = clean_ai_response(response_text)
        
        # Determine Query Type for logging
        msg_lower = user_message.lower()
        query_type = 'general'
        lead_mentioned = ''
        
        if any(p in msg_lower for p in ['email', 'draft', 'write']): query_type = 'email_generation'
        elif any(p in msg_lower for p in ['tell me about', 'who is']): query_type = 'lead_info'
        
        # Simple lead extraction for logging
        lead_keywords = ['shiv', 'tony', 'james', 'logan'] # Expand as needed or use regex
        for k in lead_keywords:
            if k in msg_lower:
                lead_mentioned = k.title()
                break
        
        memory.save_conversation(user_message, response_text, query_type, lead_mentioned)
        
        return jsonify({
            "id": f"chatcmpl-{datetime.now().timestamp()}",
            "object": "chat.completion",
            "created": int(datetime.now().timestamp()),
            "model": "agridom-v1",
            "choices": [{
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": response_text
                },
                "finish_reason": "stop"
            }]
        })

    except Exception as e:
        print(f"Error in chat completion: {e}")
        return jsonify({
            "choices": [{"message": {"content": "I encountered an error processing your request."}}]
        }), 500

@app.route('/v1/history', methods=['GET'])
def get_history():
    try:
        # Filter logic can be added here if needed
        return jsonify(memory.conversations)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print(f"Starting Flask AI Server on port {PORT}...")
    app.run(host='0.0.0.0', port=PORT, debug=True)
