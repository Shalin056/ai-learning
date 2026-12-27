# AI Learning: Build Your Own Personal Chatbot

A hands-on course where I build **one personal AI assistant**, step by step, and use it to learn every major part of modern AI engineering:

**LLMs → RAG → AI Agents → MCP → Fine-Tuning → LLM Evaluation → MLOps**

Everything here is **free**: open-source tools, a small LLM running on my own laptop, and free cloud GPUs (Google Colab / Kaggle) for the parts that need one.

> **How this repo is written:** every line of code here was typed and run by me. After each piece of code runs, the README for that lesson is updated with a plain-English explanation of what the code does and the output I got.

---

## Progress tracker

| Phase | Topic | What the chatbot learns to do | Status |
|---|---|---|---|
| 0 | [Setup](lessons/00_setup/README.md) | Nothing yet: we get the computer ready | ✅ Done |
| 1 | [LLM basics](lessons/01_llm_basics/README.md) | Chat with me, remember the conversation | 🟡 In progress (1.1 and 1.2 done) |
| 2 | [RAG](lessons/02_rag/README.md) | Answer questions from *my own* documents | ⚪ Not started |
| 3 | [AI agents](lessons/03_agents/README.md) | Use tools (search, calculator, files) by itself | ⚪ Not started |
| 4 | [MCP](lessons/04_mcp/README.md) | Share its tools through a standard "plug" | ⚪ Not started |
| 5 | [Fine-tuning](lessons/05_fine_tuning/README.md) | Learn my style by training a small model | ⚪ Not started |
| 6 | [LLM evaluation](lessons/06_evaluation/README.md) | Get tested and scored automatically | ⚪ Not started |
| 7 | [MLOps](lessons/07_mlops/README.md) | Be tracked, tested and deployed like a real product | ⚪ Not started |

Legend: ✅ done · 🟡 in progress / next · ⚪ not started

---

## Project structure

```
AI LEARNING/
├── README.md            ← you are here: overview, progress, journal
├── requirements.txt     ← Python packages the project needs (grows each phase)
├── .gitignore           ← files Git must NOT upload (secrets, big files, venv)
├── .env.example         ← template for secret settings (copy to .env)
│
├── lessons/             ← one folder per phase; small practice scripts + notes
│   ├── 00_setup/
│   ├── 01_llm_basics/
│   ├── 02_rag/
│   ├── 03_agents/
│   ├── 04_mcp/
│   ├── 05_fine_tuning/
│   ├── 06_evaluation/
│   └── 07_mlops/
│
├── assistant/           ← the REAL chatbot app; grows as lessons are finished
├── notebooks/           ← Jupyter/Colab notebooks (fine-tuning needs a free GPU)
├── tests/               ← automatic tests (used heavily in Phases 6 and 7)
├── data/                ← documents the chatbot reads (private files stay local)
├── docs/                ← architecture, glossary and Git cheat sheet
└── study-material/      ← my PDF notes (kept on my PC only, not uploaded)
```

**Why two places for code?** `lessons/` is the practice area: small scripts that each teach one idea. `assistant/` is the real product. When a lesson idea works, it gets "promoted" into `assistant/`.

**How the parts fit together:** [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

---

## Quick start (on a new computer)

Full, detailed instructions: [lessons/00_setup/README.md](lessons/00_setup/README.md).

```powershell
git clone https://github.com/Shalin056/ai-learning.git
cd ai-learning
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
python lessons/00_setup/check_setup.py
```

---

## How every lesson works (the loop)

1. **Get the code**: Claude explains the idea and gives the code.
2. **Type it**: I type it myself, line by line (no copy-paste; typing is how it sticks).
3. **Run it**: I run it in the terminal and share the output.
4. **Document it**: the lesson README is updated with a simple explanation and my real output.
5. **Save it**: `git add` → `git commit` → `git push`, so GitHub always has my latest work.

Git commands for step 5: [docs/GIT_CHEATSHEET.md](docs/GIT_CHEATSHEET.md).

---

## My setup

| Thing | What I have | What it means for this course |
|---|---|---|
| Laptop | Intel i7-11390H, 16 GB RAM, Windows 11 | Plenty for coding and small models |
| GPU | Intel Iris Xe (no NVIDIA) | Small LLMs run on the CPU (a bit slow but fine). Fine-tuning runs on free Colab/Kaggle GPUs |
| Python | 3.12 | ✅ |
| Local LLM | Ollama 0.40 + `llama3.2:3b` | A 3-billion-parameter model, about 2 GB. ✅ Working |

---

## Lesson journal

A running log of what I did and learned. Newest at the bottom.

| Date | Lesson | What I did | What I learned |
|---|---|---|---|
| 2026-12-14 | [0. Setup](lessons/00_setup/README.md) | Created a venv, installed packages and Ollama, downloaded `llama3.2:3b`, put the project on GitHub, and wrote `check_setup.py`, which got a real "Hello!" from the local LLM | The PATH is only read when a terminal opens; `(.venv)` in the prompt isn't proof the venv is active; a file in use can't be deleted; model names need the exact `name:tag` |
| 2026-12-26 | [1.1 Tokenizers](lessons/01_llm_basics/README.md#lesson-11-tokenizers) | Trained a BPE tokenizer on my 7 study notes and compared vocabulary sizes of 500, 2000 and 5000 | LLMs read token IDs, not letters; frequent words become one token and rare ones get split; pin library versions so updates don't break code |
| 2026-12-27 | [1.1b Comparing tokenizers](lessons/01_llm_basics/README.md#lesson-11b-comparing-real-tokenizers) | Gave the same sentence to the GPT-2 and BERT tokenizers | Each model family has its own tokenizer, so the same word gets a different ID; `pizza` is 1 token when the training text is big enough |
| 2026-12-27 | [1.2 My first chatbot](lessons/01_llm_basics/README.md#lesson-12-my-first-chatbot-it-forgets-everything) | Built a chat loop with a local LLM, and planned the project's [architecture](docs/ARCHITECTURE.md) | The model has no memory: it only sees the messages I send each time. Silent bugs give no error, only strange answers |

---

## Useful links

- [Architecture](docs/ARCHITECTURE.md): the parts of the chatbot, and the steps I follow to build each one
- [Glossary](docs/GLOSSARY.md): every new word explained simply
- [Git cheat sheet](docs/GIT_CHEATSHEET.md): the commands used to save work to GitHub
