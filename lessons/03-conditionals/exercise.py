# Lesson 03 — Conditionals
#
# Fill in each TODO. Check:  python3 check.py 03
# ---------------------------------------------------------------

# TODO 1: Finish grade_for(score). Return a letter grade string:
#   90 or above -> "A"
#   80 to 89    -> "B"
#   70 to 79    -> "C"
#   below 70    -> "F"
def grade_for(score):
    # Hint: use if / elif / elif / else. Remember the colons and indentation.
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"


# TODO 2: Finish is_even(n). Return True if n is an even number, else False.
# Hint: a number is even when  n % 2 == 0  (no remainder when divided by 2).
def is_even(n):
    return n % 2 == 0


# TODO 3: Finish can_ride(height_cm, with_adult). A kid can ride a rollercoaster
# if they are at least 120 cm tall, OR if they are at least 100 cm AND
# accompanied by an adult (with_adult is True). Return True or False.
def can_ride(height_cm, with_adult):
    return height_cm >= 120 or (height_cm >= 100 and with_adult)


if __name__ == "__main__":
    print("grade_for(95) =", grade_for(95))
    print("is_even(4) =", is_even(4))
    print("can_ride(110, True) =", can_ride(110, True))
