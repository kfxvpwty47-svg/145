# 🚀 Code From Zero

A self-paced program to learn **coding from scratch** using **Python** and **GitHub** — no prior experience needed.

You'll write real code, run it on your own machine, and get **instant feedback** from an automated checker (both locally and on GitHub every time you push).

---

## 👋 Start here

1. **Read [`SETUP.md`](SETUP.md)** — install Python & Git, and get this project on your computer (15 min, one time).
2. **Read [`CURRICULUM.md`](CURRICULUM.md)** — the full roadmap of what you'll learn.
3. **Open the first lesson:** [`lessons/01-hello/README.md`](lessons/01-hello/README.md).
4. Repeat for each lesson: read → edit the `exercise.py` → run the checker → commit & push.

---

## 🔁 The daily loop (this is the whole game)

```
read the lesson  →  edit exercise.py  →  run the checker  →  fix until green  →  commit & push
```

**Run the checker for one lesson:**

```bash
python3 check.py 01
```

**Run the checker for ALL lessons (see your overall progress):**

```bash
python3 check.py
```

You'll see ✅ for passing exercises and ❌ with a hint for ones still to do.

---

## 📚 What's inside

| Folder | What it is |
|---|---|
| `lessons/` | One folder per lesson: a `README.md` (the teaching), an `exercise.py` (you edit this), and a test that grades it. |
| `check.py` | Your friendly local grader. Run it anytime. |
| `CURRICULUM.md` | The learning roadmap and rough time estimates. |
| `SETUP.md` | One-time install + GitHub instructions. |
| `CHEATSHEET.md` | A quick reference for Python & Git you'll use constantly. |
| `.github/workflows/grade.yml` | Auto-runs the checker on GitHub every time you push. |

---

## ✅ How you know you're done

When `python3 check.py` shows **all green**, you've completed the fundamentals — and you'll have built a small project in lesson 08 to prove it.

Good luck. The only way to learn to code is to write code. Let's go. 💪
