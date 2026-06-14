# Lesson 08 — Project: Number Guessing Game 🎯

Time to combine everything: variables, conditionals, loops, functions, and a bit of new stuff (`random` and `input`) into a **real, playable game**.

**The game:** The computer picks a secret number between 1 and 100. You guess. It tells you "too high" or "too low" until you get it. It counts your tries.

## What's new here
- `import random` — Python's toolbox for random numbers
  ```python
  import random
  secret = random.randint(1, 100)   # a random whole number from 1 to 100
  ```
- A real `while` game loop that keeps going until you win.

## Your job
You'll complete three small "brain" functions that the game relies on. The game loop in `main()` is already written for you and will work once your functions are correct. This is how real software is built: small, testable pieces wired together.

Open `exercise.py` and complete:

1. **`evaluate_guess(secret, guess)`** — returns `"correct"`, `"too high"`, or `"too low"`.
2. **`is_valid_guess(text)`** — returns `True` if `text` is a whole number from 1 to 100, else `False`.
3. **`play_summary(tries)`** — returns a friendly end message based on how many tries it took.

## Play your game!
Once your functions pass, actually play it:
```bash
python3 lessons/08-project/exercise.py
```
Type guesses and beat it. 🎉 This is *your* program — you built it.

## ✅ Check your work
```bash
python3 check.py 08
```

## 🏁 You finished the program!
Run `python3 check.py` — if it's all green, you've learned the fundamentals of programming. Commit and push your victory:
```bash
git add . && git commit -m "Complete Code From Zero 🎉" && git push
```

Now go read `CURRICULUM.md`'s "After this program" section for where to go next. Keep building. 🚀
