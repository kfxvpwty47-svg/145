# Lesson 02 — Variables & Types
#
# Fill in each TODO. Run:  python3 lessons/02-variables/exercise.py
# Check:                   python3 check.py 02
# ---------------------------------------------------------------

# TODO 1: Create four variables with the RIGHT types:
#   - city          : the string "Oslo"
#   - population     : the integer 700000   (no quotes, no commas)
#   - temperature    : the float 21.5
#   - is_capital     : the boolean True
city = "Oslo"           # <-- "Oslo"
population = 700000      # <-- 700000
temperature = 21.5      # <-- 21.5
is_capital = True       # <-- True


# TODO 2: Finish this function. It receives `age_text` (a STRING like "30")
# and must return that age PLUS one, as a number.
# Example: next_age("30")  should return  31
def next_age(age_text):
    # Hint: first convert age_text to an int, then add 1, then return it.
    return int(age_text) + 1


# TODO 3: Finish this function. It glues a first and last name into one
# string with a single space between them.
# Example: full_name("Ada", "Lovelace")  ->  "Ada Lovelace"
def full_name(first, last):
    return first + " " + last


# (Run-the-file demo — no need to edit.)
if __name__ == "__main__":
    print("City:", city, "| population:", population)
    print("Temp:", temperature, "| capital?", is_capital)
    print("next_age('30') =", next_age("30"))
    print("full_name('Ada', 'Lovelace') =", full_name("Ada", "Lovelace"))
