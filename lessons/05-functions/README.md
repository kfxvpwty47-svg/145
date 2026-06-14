# Lesson 05 — Functions 🧰

A function is a named, reusable block of code. You've been *filling in* functions already — now you'll understand them deeply and write your own from scratch.

## What you'll learn
- Defining functions with `def`
- **Parameters** (inputs) and **return values** (outputs)
- `return` vs `print` (a crucial difference!)
- Default parameter values

---

## Anatomy of a function

```python
def add(a, b):        # `a` and `b` are parameters (inputs)
    result = a + b
    return result     # send a value back to whoever called us

answer = add(2, 3)    # call it; answer is now 5
print(answer)
```

## `return` vs `print` — don't confuse these!
- `print(x)` **shows** x on screen. The value is gone after that.
- `return x` **hands x back** to your program so you can store it, do math with it, etc.

```python
def double_print(n):
    print(n * 2)          # shows it, but gives nothing back

def double_return(n):
    return n * 2          # gives the value back

x = double_return(5)      # x is 10  ✅
y = double_print(5)       # prints 10, but y is None ❌
```

Rule of thumb: **functions should usually `return`.** Let the *caller* decide whether to print.

## Default values
A parameter can have a fallback used when the caller doesn't supply one:
```python
def greet(name, greeting="Hello"):
    return greeting + ", " + name

greet("Sam")              # "Hello, Sam"
greet("Sam", "Hi")        # "Hi, Sam"
```

## Why functions matter
They let you **name an idea** and **reuse it**. Instead of copying 10 lines everywhere, you write them once and call by name. This is the single most important habit in programming.

---

## ✅ Check your work
```bash
python3 check.py 05
```

➡️ Next: [Lesson 06 — Lists](../06-lists/README.md)
