# 🗺️ Curriculum — Code From Zero

A roadmap from "never written code" to "built a small program." Go in order — each lesson builds on the last.

Each lesson folder has:
- **`README.md`** — the teaching + worked examples (read this first)
- **`exercise.py`** — code with `TODO`s for you to complete
- a test that grades your `exercise.py` automatically

**Estimated total time:** ~10–20 hours, spread over however many days/weeks you like. Consistency beats speed. 30 focused minutes a day is plenty.

---

## The lessons

| # | Lesson | You'll learn | Est. time |
|---|--------|--------------|-----------|
| 01 | **Hello, World** | Running code, `print()`, comments | 30 min |
| 02 | **Variables & Types** | Storing data: strings, numbers, booleans; input | 45 min |
| 03 | **Conditionals** | Making decisions with `if` / `elif` / `else` | 1 hr |
| 04 | **Loops** | Repeating work with `for` and `while` | 1 hr |
| 05 | **Functions** | Packaging reusable logic, arguments, return values | 1.5 hr |
| 06 | **Lists** | Collections of items, indexing, looping over data | 1.5 hr |
| 07 | **Dictionaries** | Key→value data, the backbone of real programs | 1.5 hr |
| 08 | **Project: Number Guessing Game** | Put it all together into a real program | 2–3 hr |

---

## How to work through a lesson

1. `cd` into the project and open the lesson's `README.md`. Read it slowly.
2. Open that lesson's `exercise.py` in your editor.
3. Fill in each `TODO`. Run your file anytime to see what it does:
   ```bash
   python3 lessons/01-hello/exercise.py
   ```
4. Check your work:
   ```bash
   python3 check.py 01
   ```
5. Green? 🎉 Commit & push (see `SETUP.md`). Red? Read the hint, fix, repeat. **Getting it wrong and fixing it IS the learning.**

---

## Mindset (read this when you're stuck)

- **Errors are normal and good.** Every programmer reads error messages all day. Read the *last line* of the error first — it usually tells you what's wrong.
- **Don't memorize. Look things up.** Keep [`CHEATSHEET.md`](CHEATSHEET.md) open. Pros Google constantly.
- **Type the code yourself.** Don't copy-paste from the lesson examples. Typing builds muscle memory.
- **Take breaks.** If you're stuck for 20 minutes, walk away. Solutions appear in the shower.

---

## After this program

You'll have the fundamentals. Great next steps:
- Build something *you* want — a script that renames your files, a tip calculator, a tiny website.
- Learn a domain: **web** (Flask/Django, JavaScript), **data** (pandas, NumPy), or **automation**.
- Free resources: [Python official tutorial](https://docs.python.org/3/tutorial/), [Automate the Boring Stuff](https://automatetheboringstuff.com/) (free book), [exercism.org](https://exercism.org), [Codewars](https://www.codewars.com).

Start now → [`lessons/01-hello/README.md`](lessons/01-hello/README.md)
