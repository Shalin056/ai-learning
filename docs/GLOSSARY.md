# Glossary

Every new word from the course, explained simply. New words are added as lessons introduce them.

## Tools and setup (Phase 0)

| Word | Simple meaning |
|---|---|
| **Terminal / PowerShell** | A window where you type commands instead of clicking. |
| **Python** | The programming language this whole course uses. |
| **Package / library** | Code someone else wrote that you can install and reuse (e.g. `ollama`). |
| **pip** | Python's "app store" tool: `pip install <name>` downloads a package. |
| **Virtual environment (venv)** | A private box of packages just for this project, so projects don't mess each other up. Lives in the `.venv` folder. |
| **Activate (a venv)** | Telling the terminal "use this project's box of packages". You'll see `(.venv)` at the start of the line. |
| **requirements.txt** | A shopping list of packages. `pip install -r requirements.txt` buys them all. |
| **Git** | A tool that saves snapshots ("commits") of your code over time. |
| **Repository (repo)** | A project folder that Git is tracking. |
| **Commit** | One saved snapshot, with a message saying what changed. |
| **GitHub** | A website that stores your repo online, like Google Drive for code. |
| **Remote / origin** | The online copy of your repo. `origin` is its nickname. |
| **Push** | Upload your commits to GitHub. |
| **.gitignore** | A list of files Git should never upload (secrets, big files). |
| **.env file** | A file holding secret settings like API keys. Never uploaded. |
| **PATH** | The list of folders Windows searches when you type a command like `ollama`. A terminal reads it only when it opens. |
| **localhost** | "This computer". Ollama listens at `http://localhost:11434`, so talking to it never leaves your PC. |

## Python words (Phase 0)

| Word | Simple meaning |
|---|---|
| **import** | Load a library so your code can use it. |
| **Variable** | A labelled box that holds a value, e.g. `in_venv = True`. |
| **Function call** | Running a named tool by putting `()` after its name, e.g. `platform.python_version()`. |
| **Argument** | A value you hand to a function inside the `()`, e.g. `model="llama3.2:3b"`. Names must be spelled exactly. |
| **String** | Text inside quotes, e.g. `"Hello"`. `\n` inside a string means "new line". |
| **Boolean** | A value that is either `True` or `False`. |
| **List** | An ordered collection in square brackets: `[a, b, c]`. |
| **Dictionary** | *label: value* pairs in curly brackets: `{"role": "user"}`. |
| **`!=`** | "Is not equal to". (`==` means "is equal to".) |
| **Traceback** | Python's error report. The last line says *what* went wrong; the line number says *where*. |
| **ImportError** | Python found the library, but not the part you asked for. Often a version problem. |
| **Pinning a version** | Saying which versions of a package are allowed, e.g. `tokenizers<1`, so an update can't break your code. |
| **Relative path** | A file location that starts from the folder your terminal is in, e.g. `data/corpus`. |
| **Loop (`for`)** | Repeats some lines once for each item in a list. |
| **List comprehension** | A one-line loop that builds a list: `[f.read_text() for f in files]`. |
| **f-string** | Text with values filled in: `f"Hello {name}"`. |
| **Function (`def`)** | My own named set of steps, which I can use again and again. `return` hands back the result. |
| **`while True`** | A loop that repeats forever, until `break` stops it. `continue` skips to the next round. |
| **Silent bug** | A mistake that gives no error, only wrong results. |
| **ModuleNotFoundError** | Python couldn't find a library you tried to `import`: it isn't installed, or you're outside the venv. |

## AI words (Phase 0–1)

| Word | Simple meaning |
|---|---|
| **LLM (Large Language Model)** | A program trained on huge amounts of text that predicts the next word, again and again, to write answers. |
| **Model** | The trained "brain" file. `llama3.2:3b` is one model. |
| **Parameters** | The numbers inside a model that it learned during training. "3b" = 3 billion of them. More usually means smarter but slower. |
| **Ollama** | A free app that downloads LLMs and runs them on your own computer. |
| **Inference** | Using a trained model to get an answer (as opposed to training it). |
| **Prompt** | The text you send to the model. |
| **Token** | A piece of text (a word, part of a word, or a symbol) that the model handles as one unit. |
| **Token ID** | The number that stands for a token. This is what the model actually sees. |
| **Tokenizer** | The translator that turns text into token IDs and back. |
| **Vocabulary** | The full list of tokens a tokenizer knows. |
| **BPE (Byte-Pair Encoding)** | A way to build a vocabulary: keep gluing together the most frequent pair of pieces. |
| **Encode / decode** | Encode = text to IDs. Decode = IDs back to text. |
| **Corpus** | A collection of text used for training or searching. Mine is my study notes. |
| **Hugging Face Hub** | A website where people share models, tokenizers and datasets, like GitHub for AI. |
| **Pretrained** | Already trained by someone else. `from_pretrained(...)` downloads it ready to use. |
| **Special tokens** | Extra marker tokens that aren't words, such as `[CLS]` (start) and `[SEP]` (end) in BERT. |
| **Role** | Who a chat message is from: `user` (me) or `assistant` (the model). |
| **Stateless** | Has no memory between requests. LLMs are stateless: they only know what you send this time. |
