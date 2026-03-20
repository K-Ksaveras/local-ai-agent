# Personal AI Agent

A local AI agent built with Python and Ollama that combines tool use, natural language understanding, and conversation memory.

## What it does

- **Calendar management** — add and view tasks using natural language
- **Entity extraction** — uses the LLM to clean user input before saving (e.g. *"Can you add my dentist appointment to the calendar?"* → saves `"dentist appointment"`)
- **Conversation memory** — maintains a rolling window of the last 10 messages for context-aware responses
- **Local LLM** — runs fully offline via Ollama, no API costs

## How it works

```
User Input → Task Router → Tool (calendar) or LLM Chat (with memory)
```

1. **Store Data** — JSON-based local storage for calendar and notes
2. **Define Tools** — task router with LLM-based entity extraction
3. **Connect LLM** — Ollama (mistral:7b) via `/api/chat` messages format
4. **Memory** — conversation history with a rolling 10-message window
5. **Agent Loop** — routes input to tools or LLM chat with memory

## Requirements

- Python 3.8+
- [Ollama](https://ollama.com) running locally with `mistral:7b`

```bash
ollama pull mistral:7b
```

## Usage

Run the notebook `Main.ipynb` cell by cell from top to bottom, then execute the final cell to start the agent.

```
You: Please add my job interview on Monday to the calendar.
Agent: Done! Added 'job interview on Monday' to your calendar.

You: What's the capital of France?
Agent: The capital of France is Paris.
```

## Stack

- Python
- Ollama (mistral:7b)
- Jupyter Notebook
