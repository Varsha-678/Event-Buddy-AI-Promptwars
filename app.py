import os
import json
from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Configure Gemini if API key is available
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel('gemini-1.5-flash')
else:
    model = None

# Load event data
def load_data():
    with open('event_data.json', 'r') as f:
        return json.load(f)

# Simple NLP/Intent matching fallback (if no Gemini)
def handle_query(query):
    query = query.lower()
    data = load_data()
    
    # 1. Hall queries
    if "where" in query and "hall" in query:
        for hall in data['halls']:
            if hall['name'].lower() in query:
                return f"{hall['name']} is for {hall['description']}. You can find it easily by following the main venue signs."
        return "We have Halls A, B, C, and D. Which one are you looking for?"
        
    # 2. Help desk
    if "help" in query or "support" in query or "desk" in query:
        return f"The Help Desk is located at the {data['help_desk']['location']}. {data['help_desk']['description']}"
        
    # 3. Food
    if "food" in query or "eat" in query or "hungry" in query:
        response = "We have the following food options:\n"
        for food in data['food_zones']:
            response += f"- {food['name']}: {food['location']} ({food['description']})\n"
        return response
        
    # 4. Washrooms
    if "washroom" in query or "toilet" in query or "restroom" in query:
        response = "Washrooms are located:\n"
        for w in data['washrooms']:
            response += f"- {w['location']}\n"
        return response
        
    # 5. Recommendation / Sessions
    if "recommend" in query or "next" in query or "session" in query:
        if "ai" in query:
            sessions = [s for s in data['sessions'] if s['tag'] == 'AI']
            return f"For AI, I recommend '{sessions[0]['title']}' at {sessions[0]['time']} in {sessions[0]['hall']}."
        elif "design" in query:
            sessions = [s for s in data['sessions'] if s['tag'] == 'Design']
            return f"For Design, I recommend '{sessions[0]['title']}' at {sessions[0]['time']} in {sessions[0]['hall']}."
        elif "startup" in query:
            sessions = [s for s in data['sessions'] if s['tag'] == 'Startup']
            return f"For Startups, I recommend '{sessions[0]['title']}' at {sessions[0]['time']} in {sessions[0]['hall']}."
        else:
            return "Are you interested in AI, Design, or Startups? Let me know and I'll recommend a session!"
            
    # Default fallback
    return "I am your Event Buddy! You can ask me where the halls are, where to find food, or ask for a session recommendation based on your interests (AI, Design, Startup)."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    return jsonify(load_data())

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    query = data.get('query', '')
    
    # Meaningful integration of Google Services (Gemini)
    if model:
        try:
            event_info = json.dumps(load_data())
            prompt = f"You are an Event Buddy AI for a physical event. Answer the user query concisely based ONLY on this event data: {event_info}. If the data doesn't contain the answer, say you don't know but offer to help with halls, food, or sessions. Query: {query}"
            response = model.generate_content(prompt)
            return jsonify({'answer': response.text})
        except Exception as e:
            # Fallback on error
            print(f"Gemini error: {e}")
            answer = handle_query(query)
            return jsonify({'answer': answer})
    else:
        # Fallback to local keyword matching if no API key
        answer = handle_query(query)
        return jsonify({'answer': answer})

if __name__ == '__main__':
    # Cloud Run uses the PORT environment variable
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=True)
