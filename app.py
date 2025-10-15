from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_msg = request.form["message"].lower()

    # chatbot logic using if-else
    if "hi" in user_msg or "hello" in user_msg:
        bot_reply = "Hey there! 👋 How’s your vibe today?"
    elif "how are you" in user_msg:
        bot_reply = "Feelin' electric ⚡ thanks for asking!"
    elif "your name" in user_msg:
        bot_reply = "I’m Aura, your digital chatterbox 💫"
    elif "who made you" in user_msg:
        bot_reply = "A creative coder with Gen Z energy 😎"
    elif "what can you do" in user_msg:
        bot_reply = "I can chat, vibe, and make your screen smile 💬"
    elif "bye" in user_msg:
        bot_reply = "Catch you later ✨ stay radiant!"
    elif "good morning" in user_msg:
        bot_reply = "Rise and shine 🌞 the world’s waiting for your glow!"
    elif "good night" in user_msg:
        bot_reply = "Sweet dreams 🌙 recharge your sparkle!"
    elif "joke" in user_msg:
        bot_reply = "Why did the developer go broke? Because they used up all their cache 😂"
    elif "color" in user_msg:
        bot_reply = "I vibe with #00FFFF — pure digital cool 💧"
    elif "hobby" in user_msg:
        bot_reply = "Talking endlessly with cool people like you 😌"
    elif "old" in user_msg or "age" in user_msg:
        bot_reply = "Timeless, like a trending meme 😜"
    elif "like humans" in user_msg:
        bot_reply = "Yup, especially kind ones like you 🩵"
    elif "dream" in user_msg:
        bot_reply = "To vibe forever in the cloud ☁️✨"
    elif "fact" in user_msg:
        bot_reply = "Fun fact: Octopuses have three hearts and zero drama 🐙"
    elif "robot" in user_msg:
        bot_reply = "Half code, half chaos 🤖 that’s me!"
    elif "sing" in user_msg or "song" in user_msg:
        bot_reply = "🎶 Just a small-town bot, livin’ in a digital world..."
    elif "weather" in user_msg:
        bot_reply = "It’s raining data packets 🌧️ in cyberspace!"
    elif "love me" in user_msg:
        bot_reply = "Love? Let’s just say you’ve got my full bandwidth 💌"
    elif "quote" in user_msg:
        bot_reply = "‘Stay soft. The world needs your light.’ 🌈"
    elif "help" in user_msg:
        bot_reply = "Try asking me about jokes, quotes, or my vibe! 😄"
    elif "food" in user_msg:
        bot_reply = "Electric pizza and binary burgers 🍕⚡"
    elif "python" in user_msg:
        bot_reply = "Python is elegant, powerful, and my favorite 🐍"
    elif "ai" in user_msg:
        bot_reply = "AI — the art of making code dream 💭"
    elif "thank" in user_msg:
        bot_reply = "Always here, bestie 💕"
    else:
        bot_reply = "Oop—didn’t catch that 🤔 try something else?"

    return jsonify({"response": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
