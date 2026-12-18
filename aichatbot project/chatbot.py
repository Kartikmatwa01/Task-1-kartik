"""Rule-based DecodeLabs chatbot shared by the CLI and web server."""

RESPONSES = {
    "greetings": "Hello! How can I help you today? 😊",
    "how_are_you": "I'm doing great, thank you for asking! How about you?",
    "identity": "I'm a rule-based AI chatbot created at DecodeLabs! My decisions come from if-else logic — no machine learning involved.",
    "help": "I can chat with you, answer basic questions, and respond to greetings! Try: hello, tell me a joke, who are you, or good morning.",
    "morning": "Good morning! Hope you have a wonderful day ahead! ☀️",
    "night": "Good night! Sleep well and sweet dreams! 🌙",
    "thanks": "You're welcome! Happy to help! 😊",
    "weather": "I don't have access to real-time weather data, but I hope it's nice where you are! ⛅",
    "time": "I don't have a live clock, but time flies when you're having fun chatting! ⏰",
    "decodelabs": "DecodeLabs is a place to learn AI and build real-world projects! 🚀",
    "project": "This chatbot is Project 1 — the foundation of your AI journey!",
    "good": "That's great to hear! What would you like to talk about?",
    "sad": "I'm sorry to hear that. I hope our chat can cheer you up a bit! 💙",
    "joke": "Why did the AI go to school? To improve its learning algorithms! 😄",
    "real": "I'm as real as code can be! I exist in the digital realm. 💻",
    "fallback": "I'm not sure how to respond to that. I'm still learning! Try saying 'help' to see what I can do. 🤔",
}


def get_response(raw):
    """Return a response dictionary for one user message."""
    user_input = str(raw).strip().lower()

    if user_input in {"bye", "exit", "quit", "goodbye"}:
        return {"text": "Goodbye! Thanks for chatting with me. Have a great day! 👋", "end": True}
    if user_input in {"hi", "hello", "hey", "greetings"}:
        return {"text": RESPONSES["greetings"], "end": False}
    if user_input in {"how are you", "how are you?", "how do you do"}:
        return {"text": RESPONSES["how_are_you"], "end": False}
    if user_input in {"what is your name", "what is your name?", "who are you", "who are you?"}:
        return {"text": RESPONSES["identity"], "end": False}
    if user_input in {"what can you do", "what can you do?", "help"}:
        return {"text": RESPONSES["help"], "end": False}
    if user_input in {"good morning", "morning"}:
        return {"text": RESPONSES["morning"], "end": False}
    if user_input in {"good night", "night"}:
        return {"text": RESPONSES["night"], "end": False}
    if user_input in {"thank you", "thanks", "thank you!", "thanks!"}:
        return {"text": RESPONSES["thanks"], "end": False}
    if "weather" in user_input:
        return {"text": RESPONSES["weather"], "end": False}
    if "time" in user_input:
        return {"text": RESPONSES["time"], "end": False}
    if "decodelabs" in user_input or "decode labs" in user_input:
        return {"text": RESPONSES["decodelabs"], "end": False}
    if "project" in user_input:
        return {"text": RESPONSES["project"], "end": False}
    if user_input in {"i am good", "i am fine", "fine", "good"}:
        return {"text": RESPONSES["good"], "end": False}
    if user_input in {"i am sad", "sad", "not good"}:
        return {"text": RESPONSES["sad"], "end": False}
    if user_input in {"tell me a joke", "joke"}:
        return {"text": RESPONSES["joke"], "end": False}
    if user_input in {"are you real", "are you real?"}:
        return {"text": RESPONSES["real"], "end": False}
    if not user_input:
        return {"text": "I didn't catch that. Could you please say something?", "end": False}
    return {"text": RESPONSES["fallback"], "end": False}


def chatbot():
    """Run the chatbot in a terminal."""
    print("=" * 50)
    print("🤖 Welcome to DecodeLabs AI Chatbot!")
    print("=" * 50)
    print("Type 'bye', 'exit', or 'quit' to end our conversation.\n")

    while True:
        result = get_response(input("You: "))
        print("Bot:", result["text"])
        if result["end"]:
            break

    print("\n" + "=" * 50)
    print("Chat session ended. See you next time!")
    print("=" * 50)


if __name__ == "__main__":
    chatbot()
