# Architecture: how this project is built

This page is the **plan** for the whole project: which parts there are, what each one does, and the steps I follow every time I build something.

## The big idea: one job per file

Think of a restaurant. The waiter talks to customers, the chef cooks, and the fridge stores food. If the menu changes, you don't rebuild the fridge.

Code works the same way. Each file has **one job**, so I can change one part without breaking the others.

## How a message travels through the chatbot

```
   Me
   │  "What is RAG?"
   ▼
┌──────────────────────────┐
│ INTERFACE  cli.py, web.py│  The waiter: takes my message, shows the answer
└────────────┬─────────────┘
             ▼
┌──────────────────────────┐        ┌───────────────────────────────┐
│ ENGINE     chat.py       │ ◄────► │ HELPERS                       │
│ The manager: decides     │        │ memory.py  past messages      │
│ what happens, in order   │        │ rag/       my documents       │
└────────────┬─────────────┘        │ tools/     calculator, search │
             ▼                      └───────────────────────────────┘
┌──────────────────────────┐
│ MODEL      llm.py        │  The chef: the only file that talks to Ollama
└────────────┬─────────────┘
             ▼
     Ollama (llama3.2:3b)

config.py holds the settings (such as the model name) that every part can read.
```

## The files, and when they get built

| File in `assistant/` | Its one job | Built in |
|---|---|---|
| `config.py` | Read settings from `.env` | Phase 1 |
| `llm.py` | Send messages to the model and return the answer | Phase 1 |
| `memory.py` | Remember the conversation | Phase 1 |
| `chat.py` | The engine that connects the parts | Phase 1 |
| `cli.py` | Chat in the terminal | Phase 1 |
| `web.py` | Chat in a web page | Phase 1 |
| `rag/` | Find the right pieces of my documents | Phase 2 |
| `tools/`, `agent.py` | Tools, and the loop that decides when to use them | Phase 3 |
| `mcp_server.py` | Share the tools with other AI apps | Phase 4 |

Phase 5 adds a fine-tuned model, which only needs a new model name in the settings. Phase 6 adds tests and scores in `tests/`. Phase 7 packages it all and puts it online.

## The rules

1. **One job per file.** If I need the word "and" to describe a file, it's probably two files.
2. **Only `llm.py` talks to the model.** To switch to another model or service, I change one file.
3. **No settings hidden in the code.** Model names and options live in `config.py` / `.env`.
4. **Secrets only in `.env`**, which never goes to GitHub.
5. **Keep it simple.** A file is added when a lesson needs it, not before.

## The flow for everything I build

| Step | Question to answer | Result |
|---|---|---|
| 1. **Goal** | What should it do when it's finished? | One sentence |
| 2. **Design** | Which parts does it need, and what is each part's job? | A small sketch |
| 3. **Practice** | Does the idea work in a small script? | A file in `lessons/` |
| 4. **Test** | What happens with normal input? With strange input? | Bugs found early |
| 5. **Promote** | Where does it belong in the real app? | Clean code in `assistant/` |
| 6. **Document** | Could I explain it to a beginner? | Updated READMEs |
| 7. **Save** | Is it on GitHub? | Commit and push |

Not every lesson has all 7 steps. A lesson that only teaches an idea stops at `lessons/`.
