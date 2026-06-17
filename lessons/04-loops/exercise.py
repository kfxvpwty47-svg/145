# Lesson 04 — Loops
#
# Fill in each TODO. Check:  python3 check.py 04
# ---------------------------------------------------------------

# TODO 1: Finish sum_to(n). Return the sum of all whole numbers from 1 to n
# (including n). Example: sum_to(5) = 1+2+3+4+5 = 15.
def sum_to(n):
    total = 0
    # Hint: loop with  for i in range(1, n + 1):  and add i to total each time.
    for i in range(1, n + 1):
        total += i
    return total


# TODO 2: Finish count_vowels(text). Return how many vowels (a, e, i, o, u)
# are in text. Example: count_vowels("hello") = 2.
def count_vowels(text):
    count = 0
    # Hint: loop over each letter -> for letter in text:
    #       then check if letter is in the string "aeiou".
    for letter in text:
        if letter in "aeiou":
            count += 1
    return count


# TODO 3: Finish countdown(n). Return a LIST of numbers counting DOWN from n
# to 1. Example: countdown(3) = [3, 2, 1].  countdown(0) = [].
def countdown(n):
    result = []
    # Hint: a while loop works well here. result.append(x) adds x to the list.
    current = n
    while current >= 1:
        result.append(current)
        current -= 1
    return result


if __name__ == "__main__":
    print("sum_to(5) =", sum_to(5))
    print("count_vowels('hello') =", count_vowels("hello"))
    print("countdown(3) =", countdown(3))
