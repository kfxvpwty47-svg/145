# Lesson 02 — Variables & Types 📦

Variables are labeled boxes that hold data. Today you'll learn the main **types** of data and how to convert between them.

## What you'll learn
- The four everyday types: **string**, **integer**, **float**, **boolean**
- Converting between them: `int()`, `float()`, `str()`
- Getting input from a user with `input()`

---

## The everyday types

```python
name    = "Sam"     # str   — text, always in quotes
age     = 30        # int   — whole number
height  = 1.75      # float — decimal number
is_cool = True      # bool  — True or False (capital T/F, no quotes)
```

Check a type with `type(x)`:
```python
print(type(age))      # <class 'int'>
print(type(name))     # <class 'str'>
```

## Numbers vs. text — a classic gotcha

```python
print(2 + 3)        # 5     (numbers add)
print("2" + "3")    # 23    (strings glue together!)
```

So "2" (a string) is different from 2 (a number). You convert between them:

```python
int("42")     # 42     text -> integer
float("3.5")  # 3.5    text -> float
str(42)       # "42"   number -> text
```

## Getting input

`input()` shows a prompt and gives back whatever the user types — **always as a string**.

```python
answer = input("How old are you? ")   # answer is text, e.g. "30"
age = int(answer)                     # convert to a number to do math
print("Next year you'll be", age + 1)
```

> Because tests can't type answers for you, in this lesson you'll write **functions** that *receive* values instead of calling `input()` directly. (You'll use `input()` for real in lesson 08's project.)

---

## ✅ Check your work
```bash
python3 check.py 02
```

➡️ Next: [Lesson 03 — Conditionals](../03-conditionals/README.md)
