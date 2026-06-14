# 🛠️ One-Time Setup

Do this once. It takes ~15 minutes. After this, you're ready to learn.

---

## 1. Install Python

Python is the language you'll learn. It's free.

- **Windows / Mac:** Go to <https://www.python.org/downloads/> and click the big yellow "Download Python" button. Run the installer.
  - **Windows users:** On the first installer screen, ✅ **check the box that says "Add Python to PATH"** before clicking Install. This is important.
- **Mac alternative:** If you have [Homebrew](https://brew.sh), run `brew install python`.
- **Linux:** It's probably already installed. If not: `sudo apt install python3`.

**Check it worked.** Open a terminal (see below) and type:

```bash
python3 --version
```

You should see something like `Python 3.11.x`. (On Windows you may need to type `python --version` instead.)

> **What's a terminal?** It's a text window where you type commands.
> - **Windows:** Search the Start menu for **"Terminal"** or **"PowerShell"**.
> - **Mac:** Press `Cmd+Space`, type **"Terminal"**, hit Enter.
> - **Linux:** `Ctrl+Alt+T`.

---

## 2. Install Git

Git is the tool that tracks your code's history and talks to GitHub.

- Go to <https://git-scm.com/downloads> and install for your system.
- Check it: `git --version` → you should see a version number.

Then tell Git who you are (use the same email as your GitHub account):

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

---

## 3. Install a code editor (recommended)

**VS Code** is free and beginner-friendly: <https://code.visualstudio.com/>.
Install it, then install the **Python extension** from inside it (click the Extensions icon on the left, search "Python", install).

You can use any text editor, but VS Code makes life much easier.

---

## 4. Get this project onto your computer

This project lives on GitHub. To "clone" it (download a working copy):

```bash
git clone https://github.com/kfxvpwty47-svg/145.git
cd 145
```

> Replace the URL above if your repository lives somewhere else. The green **"<> Code"** button on the GitHub page shows you the exact URL.

You're now inside the project folder. Make sure you're on your learning branch:

```bash
git checkout claude/coding-skills-learning-tsnjd1
```

---

## 5. Run the checker to confirm everything works

```bash
python3 check.py
```

You should see a list of lessons, all currently ❌ (because you haven't done them yet). That's expected! Your job is to turn them all green. ✅

---

## 6. The save-your-work loop (Git + GitHub)

Every time you finish a lesson (or just want to save progress), run these three commands:

```bash
git add .
git commit -m "Finish lesson 01"
git push
```

- `git add .` — stage all your changes.
- `git commit -m "..."` — save a snapshot with a short message.
- `git push` — upload it to GitHub.

After you push, go to your repo on GitHub and click the **"Actions"** tab — you'll see the auto-grader run your code in the cloud and report ✅/❌. That's the real professional workflow you'll use forever.

---

➡️ **Next:** open [`CURRICULUM.md`](CURRICULUM.md), then start [`lessons/01-hello/README.md`](lessons/01-hello/README.md).
