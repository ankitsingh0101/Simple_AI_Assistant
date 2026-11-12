# Simple AI Assistant

A Python-based AI assistant powered by a locally hosted LLM through [Ollama](https://ollama.com/). This project is being developed as a modular learning and experimentation project, with the goal of growing from a basic conversational assistant into a more capable AI agent.

> **Project status:** Actively evolving. Features are added incrementally, so the feature list and roadmap below are intended to be updated as the codebase develops.

## Overview

Simple AI Assistant is designed to provide a practical foundation for experimenting with modern AI-assistant concepts using Python and a local language model.

The project currently uses an Ollama-compatible OpenAI API endpoint. The model and connection settings are read from environment variables, making it possible for each user to configure their own local setup.

## Technology

- **Language:** Python
- **Local LLM runtime:** Ollama
- **Model interface:** OpenAI-compatible API
- **Example model:** `qwen3:4b`
- **Configuration:** Environment variables with a `.env` file

## Project structure

```text
Simple_AI_Assistant/
├── utilities/              # Helper utilities
├── .env.example            # Example configuration for new users
├── .gitignore
├── simple_ai_assistant.py  # Main application entry point
├── stream_test.py          # Streaming experiments/tests
├── tools.py                # Tool definitions and related logic
├── AssistantMessage...     # Assistant-related module/file
└── README.md
```

The exact contents may change as the project is refactored. Update this tree whenever files or directories are added, removed, or renamed.

## Getting started

### 1. Prerequisites

Install the following:

- Python 3.10 or newer
- [Ollama](https://ollama.com/download)
- Git

### 2. Clone the repository

```bash
git clone https://github.com/ankitsingh0101/Simple_AI_Assistant.git
cd Simple_AI_Assistant
```

### 3. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install dependencies

If the repository includes `requirements.txt`, run:

```bash
pip install -r requirements.txt
```

If it does not exist yet, add the project's Python dependencies to that file and commit it so other users can install the same dependencies.

### 5. Set up Ollama

Start Ollama, then download the example model:

```bash
ollama pull qwen3:4b
```

You can use another model supported by your Ollama installation by changing the `MODEL` value in your configuration.

### 6. Configure environment variables

Create your own `.env` file by copying the example:

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Edit `.env` with your local configuration:

```env
BASE_URL=http://127.0.0.1:11434/v1
API_KEY=ollama
MODEL=qwen3:4b
DEBUG=False
```

- `BASE_URL`: Base URL for the OpenAI-compatible API exposed by Ollama.
- `API_KEY`: API key value expected by your client configuration. For a typical local Ollama setup, a real cloud API key is generally not required; use the value expected by your application.
- `MODEL`: Ollama model name to use.
- `DEBUG`: Enable or disable application debug output, depending on how the application handles this setting.

**Security:** Never commit your `.env` file or real API credentials. The `.env.example` file should contain placeholders or safe defaults only.

### 7. Run the assistant

With Ollama running and your environment configured:

```bash
python simple_ai_assistant.py
```

If the main Python file is renamed, update this command to match the actual entry point.

## Development roadmap

The playlist that inspired this project explores the following topics. This roadmap is a guide, not a claim that every item is already implemented.

- [ ] **Conversational foundation** — reliable assistant setup and a continuous chat loop.
- [ ] **Conversation memory** — retain conversation history and manage the context window.
- [ ] **Assistant personality** — system prompts, roles, and behavior instructions.
- [ ] **Tool calling** — let the model select and invoke Python functions.
- [ ] **Parameterized tools** — validate and pass arguments to tools, such as a weather lookup.
- [ ] **Multi-step tool workflows** — execute multiple tool calls as part of one task.
- [ ] **Code quality and reliability** — modular structure, debugging, logging, and error handling.
- [ ] **Streaming responses** — display generated text incrementally.
- [ ] **Safe interruption** — handle user interruption (for example, Ctrl+C) without leaving the application in a broken state.
- [ ] **RAG knowledge base** — embeddings, similarity search, document chunking, and retrieval.
- [ ] **Knowledge-base tool** — connect retrieved documents to the assistant and provide grounded answers.

As each feature is implemented and tested, move it into the **Implemented features** section below and mark the corresponding roadmap item complete.

## Implemented features

Only list functionality that is present and working in the current repository. Add an entry here when a feature is implemented and tested.

<!-- Add verified features here. Example:
- [x] Local Ollama model integration
- [x] Streaming responses
-->

## Configuration reference

| Variable | Description | Example |
|---|---|---|
| `BASE_URL` | Ollama OpenAI-compatible API endpoint | `http://127.0.0.1:11434/v1` |
| `API_KEY` | API key value used by the client | `ollama` |
| `MODEL` | Model name available in Ollama | `qwen3:4b` |
| `DEBUG` | Application debug mode | `False` |

## Troubleshooting

**Cannot connect to Ollama**

- Make sure Ollama is installed and running.
- Check that `BASE_URL` points to the correct local endpoint.
- Confirm that the model is available by running `ollama list`.

**Model not found**

- Download the model with `ollama pull <model-name>`.
- Ensure `MODEL` in `.env` matches the installed model name.

**Missing Python packages**

- Activate the virtual environment.
- Install dependencies from `requirements.txt`.

**Configuration changes are not taking effect**

- Check that `.env` is in the project root.
- Confirm that the application loads environment variables at startup.
- Restart the application after editing `.env`.

## Contributing

Suggestions, bug reports, and improvements are welcome. If you want to contribute:

1. Fork the repository.
2. Create a branch for your change.
3. Make and test your changes.
4. Open a pull request describing what changed.

## Learning reference

This project is inspired by the **Advanced AI Playlist** by CodeStoryWithMIK:

[Watch the playlist on YouTube](https://www.youtube.com/playlist?list=PLGSKQmIKK2zQ)

The implementation in this repository may differ from the tutorial as the project evolves.

## License

No license has been specified yet. Add a `LICENSE` file before describing this repository as open source or allowing reuse under specific terms.
