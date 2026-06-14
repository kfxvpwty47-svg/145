# Lesson 04 — Loops 🔁

Computers are great at repeating things. Loops let you run the same code many times without copy-pasting.

## What you'll learn
- `for` loops with `range()`
- `while` loops
- Building up a result (a running total / accumulator)

---

## `for` + `range()`

`range(n)` gives you the numbers `0, 1, 2, ... n-1`.

```python
for i in range(5):
    print(i)        # prints 0, 1, 2, 3, 4
```

`range(start, stop)` lets you choose where to begin:
```python
for i in range(1, 4):
    print(i)        # 1, 2, 3   (stop is NOT included)
```

## The accumulator pattern (super common)
Start with a total of 0, then add to it each time around the loop:
```python
total = 0
for i in range(1, 6):   # 1,2,3,4,5
    total = total + i   # add each number
print(total)            # 15
```

## `while` loops
A `while` repeats **as long as a condition stays true**. You must change something inside, or it runs forever!
```python
count = 0
while count < 3:
    print("hi")
    count = count + 1   # without this line: infinite loop!
```

> **Stuck in an infinite loop?** Press `Ctrl + C` in the terminal to stop it.

## Handy shortcuts
```python
total += i      # same as: total = total + i
count += 1      # same as: count = count + 1
```

---

## ✅ Check your work
```bash
python3 check.py 04
```

➡️ Next: [Lesson 05 — Functions](../05-functions/README.md)
