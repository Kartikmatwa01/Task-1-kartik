# DecodeLabs AI Chatbot

A beginner-friendly rule-based chatbot with one Python response engine shared by the terminal application and browser interface. The web interface communicates with the Python backend over a local HTTP endpoint.

## Features

- Rule-based conversational responses.
- Terminal mode and browser-based interface.
- Python backend endpoint at `POST /chat`.
- Input validation and useful error responses.
- No third-party Python packages required.

## Requirements

- Python 3.8 or newer.
- A modern web browser.

## Run the browser application

Open a terminal in this folder (the folder containing `chatbot.py`) and run:

```bash
python server.py
```

Then open **http://127.0.0.1:8000** in your browser. Keep the terminal window open while using the chatbot. Press `Ctrl+C` to stop the server.

## Run the terminal application

```bash
python chatbot.py
```

## API

Send a JSON request to `POST /chat`:

```json
{"message": "hello"}
```

Example response:

```json
{"text": "Hello! How can I help you today? 😊", "end": false}
```

The endpoint accepts messages up to 2,000 characters. Invalid JSON and malformed requests receive a client error response.

## Project structure

```
aichatbot project/
├── chatbot.py                 # Shared response engine and terminal interface
├── server.py                  # Standard-library HTTP server
├── decodelabs-chatbot.html    # Browser interface
├── tests/
│   └── test_chatbot.py        # Unit tests for response logic
└── README.md
```

## Run with Docker

From this folder:

```bash
docker build -t decodelabs-chatbot .
docker run --rm -p 8000:8000 decodelabs-chatbot
```

Open http://localhost:8000. The container listens on port 8000; the local Python server defaults to 127.0.0.1 outside Docker.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Limitations and next steps

This is an educational, rule-based chatbot, not a trained language model. It does not retain conversation history or retrieve live weather/time data. Future improvements could include fuzzy matching, persistent sessions, an optional language-model provider, and deployment behind a production web server.
