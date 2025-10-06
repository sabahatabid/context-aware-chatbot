from flask import Flask, render_template, request, jsonify, session

app = Flask(__name__)
app.secret_key = "contextawarechatbot"

# Predefined question-answer pairs
qa_pairs = {
    "hi": "Hello there! How can I help you today?",
    "hello": "Hi! I’m your context-aware chatbot. Ask me anything!",
    "your name": "I’m a Context-Aware Chatbot built with Python and Flask.",
    "how are you": "I'm doing great! Thanks for asking. How are you?",
    "weather": "I can’t check live weather yet, but I hope it’s sunny where you are!",
    "your purpose": "I’m here to help demonstrate context-aware chatting using Flask sessions.",
    "who created you": "I was created by Syeda Sabahat Abid as part of a learning project!",
    "help": "Sure! You can ask me about my name, purpose, weather, or anything general.",
    "bye": "Goodbye! It was nice chatting with you.",
    "thank you": "You're very welcome! 😊"
}


@app.route("/")
def home():
    if "history" not in session:
        session["history"] = []
    return render_template("index.html", history=session["history"])


@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.form["message"].strip().lower()
    history = session.get("history", [])

    # Search for an answer
    response = None
    for key in qa_pairs:
        if key in user_message:
            response = qa_pairs[key]
            break

    # Context-based fallback
    if not response:
        if history:
            last_message = history[-1]["user"]
            response = f"Hmm, earlier you mentioned '{last_message}'. Could you clarify what you mean by '{user_message}'?"
        else:
            response = "I'm not sure about that yet, but I’ll try to remember it next time."

    # Store history in session
    history.append({"user": user_message, "bot": response})
    session["history"] = history

    return jsonify({"response": response})


@app.route("/clear", methods=["POST"])
def clear():
    session.pop("history", None)
    return jsonify({"status": "cleared"})


if __name__ == "__main__":
    app.run(debug=True)

