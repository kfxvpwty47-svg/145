# Lesson 06 — Lists 📋

A list holds many values in order — a shopping list, a row of scores, a queue of tasks. Lists are everywhere.

## What you'll learn
- Creating lists and reading items by **index**
- Adding, changing, removing items
- Looping over a list
- Useful tools: `len()`, `in`, `sum()`, `max()`, `min()`, `sorted()`

---

## Creating and indexing
```python
fruits = ["apple", "pear", "fig"]
fruits[0]     # "apple"  — counting starts at ZERO
fruits[1]     # "pear"
fruits[-1]    # "fig"    — negative counts from the end
len(fruits)   # 3
```
> 🧠 The first item is index `0`, not `1`. This trips up everyone at first.

## Changing a list
```python
fruits.append("kiwi")      # add to the end  -> [..., "kiwi"]
fruits[0] = "apricot"      # replace an item
fruits.remove("pear")      # remove by value
"fig" in fruits            # True  — membership test
```

## Looping over a list
```python
for fruit in fruits:
    print(fruit)
```

## Built-in helpers for number lists
```python
scores = [70, 90, 85]
sum(scores)      # 245
max(scores)      # 90
min(scores)      # 70
len(scores)      # 3
sorted(scores)   # [70, 85, 90]  (returns a new sorted list)
```

Average = `sum(scores) / len(scores)`.

---

## ✅ Check your work
```bash
python3 check.py 06
```

➡️ Next: [Lesson 07 — Dictionaries](../07-dictionaries/README.md)
