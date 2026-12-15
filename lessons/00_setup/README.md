# Phase 0: Setup

**Goal:** get the computer ready, so that by the end of this phase:

- Python runs inside a private **virtual environment**
- a real LLM runs **on my own laptop** through Ollama
- the project is saved on **GitHub**
- my first script, `check_setup.py`, confirms everything works

**Status:** ✅ Done (2026-12-14)

---

## The big picture: what are we installing, and why?

| Tool | Simple description | Why we need it |
|---|---|---|
| **Python** | The programming language | We write all our code in it |
| **VS Code** | A text editor made for code | To type code and run the terminal in one window |
| **Git** | A "save game" tool for code | To keep snapshots of every step |
| **GitHub** | A website for storing Git projects | An online backup and a portfolio to show others |
| **Virtual environment** | A private box of Python packages | Keeps this project's packages separate from everything else on the PC |
| **Ollama** | An app that runs LLMs locally | A free ChatGPT-like model with no API bill and no internet needed |

---

## Step 0: Clean slate (only because we're restarting)

We tried this once before, so the folder has leftovers: an old Git history (`.git`), an old virtual environment (`.venv`) and two old lesson folders. Since we're starting from the beginning, delete them so you can create each one yourself.

Open PowerShell in the project folder and run:

```powershell
Remove-Item .git, .venv -Recurse -Force
```
- `Remove-Item` = delete. `-Recurse` = including everything inside. `-Force` = include hidden folders (`.git` is hidden).
- The old Git history was never uploaded anywhere, so nothing online is lost.

> **Problem I hit: `Access to the path 'python.exe' is denied`**
> **Why:** VS Code was *using* `.venv\Scripts\python.exe`. It switches the venv on in every new terminal, and a VS Code extension (isort) runs in the background with that Python. Windows won't delete a file that a running program has open.
> **Fix:** close VS Code completely (**File → Exit**), delete the folder from a normal PowerShell window, then reopen VS Code:
> ```powershell
> cd "C:\Users\shali\Documents\shalin\AI LEARNING"
> Remove-Item .venv -Recurse -Force
> ```
> **Lesson:** a file that's "in use" can't be deleted. Close whatever is using it first.

```powershell
Remove-Item lessons\00_foundations, lessons\01_llm -Recurse -Force
```
- This deletes the old tokenizer script. You'll write it again, properly explained, in Phase 1.

**Don't delete** `study-material/` or `data/corpus/`. Those are your notes; `.gitignore` keeps them off GitHub.

---

## Step 1: Open the project in VS Code

1. Open **VS Code**.
2. **File → Open Folder…** → choose `Documents\shalin\AI LEARNING`.
3. Open a terminal inside VS Code: **Terminal → New Terminal** (or press `` Ctrl+` ``).
4. The terminal should say `PS C:\Users\shali\Documents\shalin\AI LEARNING>`. That's your **project folder**. Run every command in this guide from here.

---

## Step 2: Check Python

```powershell
python --version
```
**Expected:** `Python 3.12.9` (any 3.10 or newer is fine).

If it says *"not recognized"*, install Python from [python.org/downloads](https://www.python.org/downloads/) and **tick "Add python.exe to PATH"** on the first installer screen.

---

## Step 3: Check Git and tell it who you are

```powershell
git --version
```
**Expected:** `git version 2.xx`. If not installed: [git-scm.com/download/win](https://git-scm.com/download/win), clicking Next through the defaults.

Git stamps your name and email on every save point. Check what it has:

```powershell
git config --global user.name
```
```powershell
git config --global user.email
```

If either is empty, set them. Use GitHub's private "noreply" email so your real email stays hidden. Find it at GitHub → **Settings → Emails** (it looks like `12345678+Shalin056@users.noreply.github.com`).

```powershell
git config --global user.name "Shalin056"
```
```powershell
git config --global user.email "YOUR-NOREPLY-EMAIL-HERE"
```

---

## Step 4: Create and activate a virtual environment

```powershell
python -m venv .venv
```
- `python -m venv` = "run Python's built-in venv tool".
- `.venv` = the name of the folder it creates. It holds a private copy of Python plus every package we install.

```powershell
.\.venv\Scripts\Activate.ps1
```
- This **activates** the environment. Your prompt now starts with **`(.venv)`**.
- ⚠️ Do this **every time you open a new terminal**. If `(.venv)` isn't showing, packages will "disappear".

**If you get** *"running scripts is disabled on this system"*: Windows blocks scripts by default. Allow scripts that you created yourself, for your user only, then try activating again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

**Tip:** VS Code may ask *"We noticed a new environment… select it?"*. Click **Yes**. Then VS Code activates it for you in new terminals.

---

## Step 5: Install the Python packages

```powershell
python -m pip install --upgrade pip
```
Updates pip, the package installer, to its newest version.

```powershell
pip install -r requirements.txt
```
- `-r requirements.txt` = "install everything listed in this file".
- Right now that's `ollama` (to talk to the local LLM from Python) and `python-dotenv` (to read the `.env` settings file).

Check it worked:
```powershell
pip list
```
You should see `ollama` and `python-dotenv` in the list.

---

## Step 6: Install Ollama and download a model

**Install** (pick one):
- **Website:** download the Windows installer from [ollama.com/download](https://ollama.com/download) and run it, **or**
- **Command line:**
  ```powershell
  winget install Ollama.Ollama
  ```

**Close the terminal and open a new one** (the new terminal picks up the `ollama` command), then activate the venv again (Step 4).

Check it:
```powershell
ollama --version
```

**Download a model** (about 2 GB, takes a few minutes):
```powershell
ollama pull llama3.2:3b
```
- `llama3.2` = Meta's Llama 3.2 model family. `3b` = 3 billion parameters, small enough for a laptop without a graphics card.

> **Problem I hit: `The term 'ollama' is not recognized`, even though Ollama was installed**
> **Why:** installing a program adds its folder to the **PATH**, the list of folders Windows searches when you type a command. A terminal reads the PATH only **once, when it opens**. VS Code is worse: its terminals copy the PATH VS Code had **when VS Code itself started**, so even a brand-new VS Code terminal can't see a program installed after that.
> **Fix:** close VS Code completely (**File → Exit**) and reopen it.
> A quicker trick reloads the PATH in the current terminal, but it has a **side effect**: it throws the venv's folder off the PATH too. The prompt still says `(.venv)`, yet `python` is now the main Python, not the venv's. So after using it, restart VS Code anyway. (`deactivate` + activate doesn't help: `deactivate` puts back the *old* PATH, the one without Ollama.)
> ```powershell
> $env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
> ```
> Check which Python a terminal really uses with `(Get-Command python).Source`. It should end in `.venv\Scripts\python.exe`.
>
> **Second mistake: `llama3.2.3b` instead of `llama3.2:3b`.** The **colon** matters: the part before it is the model name, the part after it is the size (the "tag"). With a dot, Ollama looks for a model that doesn't exist.

**Talk to it** directly in the terminal:
```powershell
ollama run llama3.2:3b
```
Type a question, press Enter, and watch it answer. Type `/bye` to exit.

> 🐢 **Slow?** Your laptop runs the model on the CPU, so a few words per second is normal. For a faster, smaller model, run `ollama pull llama3.2:1b`.

---

## Step 7: Put the project on GitHub

### 7a. Create an empty repo on the website
1. Go to [github.com/new](https://github.com/new) (sign in as **Shalin056**).
2. **Repository name:** `ai-learning`
3. **Description:** `Learning LLMs, RAG, agents, MCP, fine-tuning, evaluation and MLOps by building my own chatbot`
4. **Public** (a portfolio others can see) or **Private** (only you). Your choice.
5. ⚠️ Leave **"Add a README"**, **.gitignore** and **license** all **unticked**. We already have these files; GitHub creating its own copies causes a conflict.
6. Click **Create repository**.

### 7b. Turn the folder into a Git repo and upload it
Run these one at a time in the project folder:

```powershell
git init -b main
```
Starts tracking this folder with Git. `-b main` names the main branch "main".

```powershell
git add .
```
Stages every file (except what `.gitignore` excludes).

```powershell
git status
```
**Check the list carefully:** you should see `README.md`, `lessons/`, `docs/` and so on, but **NOT** `.venv`, `study-material` or `data/corpus`. If those appear, stop and tell Claude.

```powershell
git commit -m "Set up project structure"
```
Creates your first save point.

```powershell
git remote add origin https://github.com/Shalin056/ai-learning.git
```
Tells Git where the online copy lives and nicknames it `origin`.

```powershell
git push -u origin main
```
Uploads everything. `-u` remembers the destination, so next time plain `git push` is enough.
- The first time, a **browser window opens asking you to sign in to GitHub**. Sign in and approve it. Git remembers this, so you only do it once.

Refresh `https://github.com/Shalin056/ai-learning`. Your README is now on the internet 🎉

---

## Step 8: Your first code, `check_setup.py`

**File:** [`check_setup.py`](check_setup.py)
**Purpose:** a "health check" that tests the four things this course needs, in order. If something is broken, the step where it stops tells you exactly what to fix.

### The code

```python
import sys
import platform

print("=== 1. Python ===")
print("Version: ", platform.python_version())

print("\n=== 2. Virtual environment ===")
in_venv = sys.prefix != sys.base_prefix
print("Inside the .venv?", in_venv)

print("\n=== 3. Packages ===")
import ollama
import dotenv
print("ollama and python-dotenv are installed")

print("\n=== 4. Local LLM ===")
reply = ollama.chat(
    model = "llama3.2:3b",
    messages = [{"role": "user", "content": "Say hello to me in one short sentence."}],
)

print("The model says: ", reply.message.content)
```

### Line by line

**Lines 1–2: bring in tools**
```python
import sys
import platform
```
`import` means "load this library so I can use it". Both of these come **built into Python**, so there's nothing to install.
- `sys` = information about the Python program that's running right now.
- `platform` = information about the computer and the Python version.

**Lines 4–5: Check 1, Python version**
```python
print("=== 1. Python ===")
print("Version: ", platform.python_version())
```
- `print(...)` shows text in the terminal.
- `platform.python_version()` asks "which Python version is this?" and gives back text like `"3.12.9"`.
- The `.` in `platform.python_version` means "the `python_version` tool that lives inside `platform`".
- The `()` at the end means "run it now". A name with `()` after it is a **function call**.
- When `print` gets several things separated by commas, it prints them side by side with a space between. That's why the output has two spaces in `Version:  3.12.9`: one inside the text `"Version: "` and one added by `print`.

**Lines 7–9: Check 2, are we inside the virtual environment?**
```python
print("\n=== 2. Virtual environment ===")
in_venv = sys.prefix != sys.base_prefix
print("Inside the .venv?", in_venv)
```
- `\n` inside text means "new line". It adds the blank line between sections.
- `sys.prefix` = the folder of the Python **running right now**.
- `sys.base_prefix` = the folder of the **main Python installed on the PC** (`C:\Python312`).
- `!=` means "is not equal to". If the two folders are **different**, we're running the venv's private copy, so we're inside the venv.
- The answer, `True` or `False`, is stored in a **variable** called `in_venv`. A variable is a labelled box that holds a value.

**Lines 11–14: Check 3, packages**
```python
print("\n=== 3. Packages ===")
import ollama
import dotenv
print("ollama and python-dotenv are installed")
```
- These two libraries are **not** built into Python. They came from `pip install -r requirements.txt`. (The package is called `python-dotenv`, but you import it as `dotenv`.)
- If either one is missing, Python stops right here with `ModuleNotFoundError`. That way, you know the problem is the packages.
- Normally all `import`s go at the top of a file. Here they're placed in Check 3 on purpose, so a missing package shows up as "Check 3 failed".

**Lines 16–20: Check 4, talk to the LLM**
```python
reply = ollama.chat(
    model = "llama3.2:3b",
    messages = [{"role": "user", "content": "Say hello to me in one short sentence."}],
)
```
- `ollama.chat(...)` sends a chat to the Ollama app running on this PC. Behind the scenes, Python sends a web request to `http://localhost:11434`, the "address" where Ollama listens. `localhost` means "this computer", so nothing goes to the internet.
- `model = "llama3.2:3b"`: which model should answer.
- `messages = [ ... ]`: the conversation so far. It's a **list** (the square brackets `[ ]`) because a chat can have many messages. Right now there's just one.
- Each message is a **dictionary** (the curly brackets `{ }`), a set of *label: value* pairs:
  - `"role": "user"` → this message comes from me (the model's own replies have the role `"assistant"`).
  - `"content": "..."` → the actual words.
- The model's answer is stored in the variable `reply`.

**Line 22: show the answer**
```python
print("The model says: ", reply.message.content)
```
`reply` holds a lot of information (which model answered, how long it took and so on). `reply.message.content` digs in to get just the text of the answer.

### My output

```
=== 1. Python ===
Version:  3.12.9

=== 2. Virtual environment ===
Inside the .venv? True

=== 3. Packages ===
ollama and python-dotenv are installed

=== 4. Local LLM ===
The model says:  Hello!
```
✅ All four checks pass. A real LLM answered from my own laptop.

**Why only "Hello!"?** I asked for "one short sentence", and small models often take that very literally. In Phase 1 we'll learn **system prompts** and **temperature**, which shape how the model answers.

### Errors I hit on the way (and what they taught me)

| What I saw | Cause | Fix | Lesson |
|---|---|---|---|
| `Inside the .venv? False`, then `ModuleNotFoundError: No module named 'ollama'` | The terminal's PATH had been reset, so `python` meant the main Python, not the venv's, even though the prompt said `(.venv)` | Restarted VS Code | The health check caught it at Check 2, which is exactly what it's for. `(.venv)` in the prompt isn't proof; `sys.prefix` is |
| (spotted before running) `message =` instead of `messages =` | Typo | Added the `s` | Function arguments must be spelled exactly. Python would have said `unexpected keyword argument 'message'` |

---

## What I learned in this phase

- **A virtual environment** keeps each project's packages separate. Always check that it's switched on.
- **The PATH** is the list of folders Windows searches for commands. A terminal only reads it when it opens, so after installing something, restart the terminal (or VS Code).
- **A file that's in use can't be deleted.** Close the program using it first.
- **Ollama** runs an LLM on my own laptop, for free, with no internet needed. Python talks to it through `localhost`.
- **Model names are exact:** `llama3.2:3b`, with a colon between the name and the size.
- **Git basics:** `init` → `add` → `commit` → `push` saves my work to GitHub.
- **Reading errors:** the last line of a traceback says *what* went wrong, and the line number says *where*.
