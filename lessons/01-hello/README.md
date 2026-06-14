# Lesson 01 — Hello, World 👋

Welcome! Every programmer's first program prints "Hello, World". Today you'll run code for the first time.

## What you'll learn
- How to run a Python file
- The `print()` function — how to show text on screen
- Comments — notes for humans that the computer ignores
- Variables — giving a name to a value (a sneak peek; more in lesson 02)

---

## 1. `print()` shows text

```python
print("Hello, World")
```

`print(...)` takes whatever is inside the parentheses and displays it. Text goes inside **quotes** — `"like this"` or `'like this'` (both work).

## 2. Comments are notes the computer ignores

Anything after a `#` on a line is a comment. Use them to explain *why*.

```python
# This line prints a greeting:
print("Hello, World")   # you can also comment at the end of a line
```

## 3. Variables store a value under a name

```python
name = "Ada"
print(name)        # shows: Ada
print("Hi", name)  # shows: Hi Ada   (print can take several things, separated by commas)
```

---

## ▶️ Run it yourself

In your terminal, from the project folder, run:

```bash
python3 lessons/01-hello/exercise.py
```

Right now it has blanks (`TODO`s). Open `exercise.py` in your editor and fill them in.

## ✅ Check your work

```bash
python3 check.py 01
```

Turn it green, then save your progress:

```bash
git add . && git commit -m "Finish lesson 01" && git push
```

➡️ Next: [Lesson 02 — Variables & Types](../02-variables/README.md)
