# 🤖 DecodeLabs AI Chatbot

A beginner-friendly, rule-based AI chatbot built in Python that responds to user input using if-else logic. This project demonstrates foundational AI concepts through explicit, hand-crafted decision-making — no machine learning required.

---

## 📌 Project Overview

This chatbot is **Project 1** in the DecodeLabs AI curriculum. It introduces core concepts like:

- Conversational loop design
- Input parsing and normalization
- Rule-based (symbolic) AI logic
- User experience through terminal interaction

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your machine
- No external libraries required — uses only the Python standard library

### Installation

1. Clone or download this repository.
2. Navigate to the project folder.
3. Run the chatbot:

```bash
python chatbot1.py
```

---

## 💬 Usage

Once the chatbot starts, type your message at the `You:` prompt and press Enter. The bot will respond instantly.

**To end the conversation**, type any of the following:

```
bye | exit | quit | goodbye
```

### Example Interaction

```
==================================================
🤖 Welcome to DecodeLabs AI Chatbot!
==================================================
Hi! I'm your friendly AI assistant.
Type 'bye', 'exit', or 'quit' to end our conversation.

You: hello
Bot: Hello! How can I help you today?

You: tell me a joke
Bot: Why did the AI go to school? To improve its learning algorithms! 😄

You: bye
Bot: Goodbye! Thanks for chatting with me. Have a great day! 👋
```

---

## 🧠 Supported Commands & Topics

| Category        | Example Inputs                              |
|-----------------|---------------------------------------------|
| Greetings       | `hi`, `hello`, `hey`, `greetings`           |
| Farewells       | `bye`, `exit`, `quit`, `goodbye`            |
| How are you     | `how are you`, `how do you do`              |
| About the bot   | `who are you`, `what can you do`, `help`    |
| Time of day     | `good morning`, `good night`                |
| Gratitude       | `thank you`, `thanks`                       |
| Weather         | any message containing `weather`            |
| Time            | any message containing `time`              |
| DecodeLabs      | `decodelabs`, `decode labs`, `project`      |
| Emotions        | `i am good`, `i am sad`, `fine`             |
| Fun             | `tell me a joke`, `are you real`            |
| Empty input     | *(blank)*                                   |

For any unrecognized input, the bot gives a friendly fallback response and suggests typing `help`.

---

## 🗂️ Project Structure

```
chatbot1.py      # Main chatbot script
README.md        # Project documentation
```

---

## ⚙️ How It Works

1. The program enters a `while True` loop to keep the conversation going.
2. User input is collected via `input()`, then normalized with `.strip().lower()` to handle variations in spacing and capitalization.
3. A series of `if-elif-else` conditions match the input against known phrases and keywords.
4. A matching response is printed to the terminal.
5. The loop exits when the user types a farewell command.

---

## 🔭 Possible Improvements

- Add support for more topics and richer responses
- Integrate a `datetime` module to answer real time/date questions
- Use a dictionary or JSON file to store responses (easier to maintain)
- Add fuzzy matching for typo tolerance
- Upgrade to an NLP-based model (e.g. using `nltk` or `transformers`) for smarter replies

---

## 👨‍💻 About DecodeLabs

DecodeLabs is a hands-on AI learning platform where you build real-world projects from the ground up. This chatbot is your first step into the world of AI development!

---

## 📄 License

This project is intended for educational purposes as part of the DecodeLabs curriculum.
