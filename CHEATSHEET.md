# 📎 Cheat Sheet — keep this open while you code

## Python basics

```python
# This is a comment. Python ignores it. Use them to explain your code.

print("Hello")          # show text on screen

name = "Sam"            # a string (text), in quotes
age = 30                # an integer (whole number)
price = 9.99            # a float (decimal number)
is_open = True          # a boolean (True or False)

answer = input("Q? ")   # ask the user; ALWAYS gives back a string
age = int(answer)       # convert a string to a number
text = str(123)         # convert a number to a string
```

### Math
```python
a + b    # add
a - b    # subtract
a * b    # multiply
a / b    # divide (gives a float, e.g. 5/2 == 2.5)
a // b   # divide, drop the remainder (5 // 2 == 2)
a % b    # remainder / "modulo" (5 % 2 == 1)
a ** b   # power (2 ** 3 == 8)
```

### Comparisons (give True/False)
```python
==   equal to          !=   not equal to
<    less than         >    greater than
<=   less or equal     >=   greater or equal
```

### Decisions
```python
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

### Loops
```python
for i in range(5):       # 0, 1, 2, 3, 4
    print(i)

for item in my_list:     # each item in a list
    print(item)

while count < 10:        # repeat while the condition is True
    count = count + 1
```

### Functions
```python
def greet(name):         # define a function
    return "Hi " + name  # send a value back

message = greet("Sam")   # call it
```

### Lists (ordered collection)
```python
fruits = ["apple", "pear", "fig"]
fruits[0]            # "apple"  (counting starts at 0!)
fruits[-1]           # "fig"    (last item)
fruits.append("kiwi")# add to the end
len(fruits)          # how many items
"apple" in fruits    # True
```

### Dictionaries (key → value)
```python
person = {"name": "Sam", "age": 30}
person["name"]            # "Sam"
person["age"] = 31        # change a value
person["city"] = "Oslo"   # add a new key
for key in person:        # loop over keys
    print(key, person[key])
```

---

## Git / GitHub commands

```bash
git status                 # what changed?
git add .                  # stage all changes
git commit -m "message"    # save a snapshot
git push                   # upload to GitHub
git pull                   # download latest from GitHub
git log --oneline          # see your history
```

**The save loop after each lesson:**
```bash
git add .
git commit -m "Finish lesson 03"
git push
```

---

## Reading an error message

```
Traceback (most recent call last):
  File "exercise.py", line 5, in <module>
    print(nam)
NameError: name 'nam' is not defined
```
👉 Read the **last line** first: `NameError: name 'nam' is not defined` — you typed `nam` instead of `name`. The line number (`line 5`) tells you where.

Common errors:
- **`SyntaxError`** — a typo: missing `:`, `)`, or quote.
- **`NameError`** — you used a variable/word Python doesn't know (typo, or not defined yet).
- **`IndentationError`** — your spacing is off. Use 4 spaces to indent inside `if`/`for`/`def`.
- **`TypeError`** — mixing incompatible things, e.g. adding a number to a string.
