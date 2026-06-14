# Lesson 07 — Dictionaries 🗂️

A dictionary stores data as **key → value** pairs, like a real dictionary maps a word to its definition. They're how real programs model "things with properties" (a user, a product, a game state).

## What you'll learn
- Creating dictionaries and looking up values by key
- Adding and changing entries
- Checking for keys and looping over them
- Counting things with a dictionary (a classic pattern)

---

## Create and look up
```python
person = {"name": "Sam", "age": 30}
person["name"]      # "Sam"
person["age"]       # 30
```

## Add and change
```python
person["age"] = 31        # change an existing value
person["city"] = "Oslo"   # add a new key
```

## Check and read safely
```python
"name" in person          # True
person.get("email")       # None if missing (no crash)
person.get("email", "?")  # "?" as a fallback
```
> Using `person["email"]` when the key doesn't exist **crashes** with a `KeyError`. `.get()` is the safe way.

## Loop over a dictionary
```python
for key in person:
    print(key, "->", person[key])

for key, value in person.items():   # keys and values together
    print(key, value)
```

## The counting pattern (very common!)
Count how many times each item appears:
```python
votes = ["a", "b", "a", "a", "b"]
counts = {}
for v in votes:
    counts[v] = counts.get(v, 0) + 1
# counts is now {"a": 3, "b": 2}
```

---

## ✅ Check your work
```bash
python3 check.py 07
```

➡️ Next: [Lesson 08 — Project](../08-project/README.md)
