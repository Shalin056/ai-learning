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

## AI words (Phase 0–1)

| Word | Simple meaning |
|---|---|
| **LLM (Large Language Model)** | A program trained on huge amounts of text that predicts the next word, again and again, to write answers. |
| **Model** | The trained "brain" file. `llama3.2:3b` is one model. |
| **Parameters** | The numbers inside a model that it learned during training. "3b" = 3 billion of them. More usually means smarter but slower. |
| **Ollama** | A free app that downloads LLMs and runs them on your own computer. |
| **Inference** | Using a trained model to get an answer (as opposed to training it). |
| **Prompt** | The text you send to the model. |
