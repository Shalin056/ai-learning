# Git cheat sheet

Git is a "save game" system for code. Every **commit** is a save point you can go back to. **GitHub** is a website that keeps a copy of those save points online.

## The 3 places your work lives

```
 Your files  ──git add──►  Staging area  ──git commit──►  Local history  ──git push──►  GitHub
 (folder)                  ("ready to save")              (on your PC)                 (online)
```

- **git add**: choose which changes go into the next save.
- **git commit**: make the save point, with a short message describing it.
- **git push**: upload your save points to GitHub.

## The loop after every lesson

Run these in the project folder (the terminal path should end in `AI LEARNING`):

```powershell
git status
```
Shows what changed. Red = changed but not added. Green = added and ready to commit.

```powershell
git add .
```
Adds **all** changes (the `.` means "everything in this folder"). Files listed in `.gitignore` are skipped automatically.

```powershell
git commit -m "Lesson 0.1: check setup script"
```
Creates the save point. `-m` means "message". Write what you did, in a few words.

```powershell
git push
```
Uploads to GitHub. Refresh your repo page in the browser to see it.

## Other useful commands

| Command | What it does |
|---|---|
| `git log --oneline` | List your save points, one per line (press `q` to exit) |
| `git diff` | Show exactly which lines changed since the last commit |
| `git restore <file>` | Undo changes to a file you haven't committed yet (careful: they're lost) |
| `git remote -v` | Show which GitHub repo this folder is connected to |

## Common problems

| Message | What it means | Fix |
|---|---|---|
| `nothing to commit, working tree clean` | No changes since the last save | Nothing to do 🙂 |
| `Please tell me who you are` | Git doesn't know your name/email | Run the two `git config --global` commands in [the setup lesson](../lessons/00_setup/README.md) |
| `rejected ... fetch first` | GitHub has changes your PC doesn't (e.g. you edited on the website) | Run `git pull`, then `git push` again |
| `fatal: not a git repository` | You're in the wrong folder | `cd` into the `AI LEARNING` folder |
