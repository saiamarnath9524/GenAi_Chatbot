from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()
app = Flask(__name__)
CORS(app)


genai.configure(api_key=os.getenv("API_KEY"))

model = genai.GenerativeModel("gemini-3-flash-preview")


chat_history = []

@app.route("/chat", methods=["POST"])
def chat():
    global chat_history

    data = request.get_json()
    user_message = data.get("message", "")
    print(user_message)
    if not user_message:
        return jsonify({"reply": "Please type a message."})

    
    chat_history.append("User: " + user_message)

    try:
      
        prompt = "\n".join(chat_history)

        response = model.generate_content(prompt)
        bot_reply = response.text

       
        chat_history.append("Bot: " + bot_reply)

        return jsonify({"reply": bot_reply})

    except Exception as e:
        print("🔥 REAL ERROR:", e)
        return jsonify({"reply": "❌ Gemini API error"})


@app.route("/reset", methods=["POST"])
def reset_chat():
    global chat_history
    chat_history = []
    return jsonify({"message": "Chat reset successful"})


if __name__ == "__main__":
    app.run(debug=True)
