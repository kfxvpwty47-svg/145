# Lesson 03 — Conditionals 🔀

Programs make decisions. "If the user is logged in, show the dashboard, otherwise show the login page." That's a conditional.

## What you'll learn
- `if`, `elif`, `else`
- Comparisons (`==`, `!=`, `<`, `>`, `<=`, `>=`)
- Combining conditions with `and`, `or`, `not`
- **Indentation** — how Python knows what's "inside" an `if`

---

## The shape of an `if`

```python
temperature = 30

if temperature > 25:
    print("It's hot")
elif temperature > 15:
    print("It's mild")
else:
    print("It's cold")
```

Read it as: *if the first thing is true, do its block; otherwise check the next; otherwise do the `else`.*

### ⚠️ Indentation matters
The lines **inside** an `if` are indented (4 spaces). That indentation is how Python knows they belong to the `if`. Mismatched spaces cause an `IndentationError`.

```python
if x > 0:
    print("positive")   # 4 spaces in — runs only when x > 0
print("done")           # not indented — always runs
```

## `==` compares, `=` assigns
```python
x = 5        # assign: put 5 into x
x == 5       # compare: is x equal to 5? -> True
```
A super common beginner bug is writing `=` when you mean `==`.

## Combining conditions
```python
age = 20
if age >= 18 and age < 65:
    print("working age")

if day == "Sat" or day == "Sun":
    print("weekend")

if not is_raining:
    print("go outside")
```

---

## ✅ Check your work
```bash
python3 check.py 03
```

➡️ Next: [Lesson 04 — Loops](../04-loops/README.md)
