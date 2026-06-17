# Lesson 05 — Functions
#
# Write these functions yourself. Check:  python3 check.py 05
# ---------------------------------------------------------------

# TODO 1: Write area_of_rectangle(width, height) that RETURNS width * height.
def area_of_rectangle(width, height):
    return width * height


# TODO 2: Write is_palindrome(word) that RETURNS True if the word reads the
# same forwards and backwards, else False.
# Examples: "racecar" -> True, "hello" -> False, "a" -> True.
# Hint: word[::-1] gives the word reversed.
def is_palindrome(word):
    return word == word[::-1]


# TODO 3: Write greet(name, greeting="Hello") that RETURNS a greeting like
# "Hello, Sam". It should use the `greeting` parameter, which defaults to
# "Hello" when the caller doesn't provide one.
# Examples: greet("Sam") -> "Hello, Sam";  greet("Sam", "Hi") -> "Hi, Sam"
def greet(name, greeting="Hello"):
    return greeting + ", " + name


# TODO 4: Write apply_discount(price, percent) that RETURNS the price after
# removing `percent` percent. Example: apply_discount(100, 20) -> 80.0
# Hint: subtract price * (percent / 100) from price.
def apply_discount(price, percent):
    return price - price * (percent / 100)


if __name__ == "__main__":
    print("area_of_rectangle(3, 4) =", area_of_rectangle(3, 4))
    print("is_palindrome('racecar') =", is_palindrome("racecar"))
    print("greet('Sam') =", greet("Sam"))
    print("apply_discount(100, 20) =", apply_discount(100, 20))
