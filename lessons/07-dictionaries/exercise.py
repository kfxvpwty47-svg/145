# Lesson 07 — Dictionaries
#
# Write these functions. Check:  python3 check.py 07
# ---------------------------------------------------------------

# TODO 1: Write make_person(name, age) that RETURNS a dictionary with two keys:
#   "name" -> the name argument, and "age" -> the age argument.
# Example: make_person("Sam", 30) -> {"name": "Sam", "age": 30}
def make_person(name, age):
    return {"name": name, "age": age}


# TODO 2: Write get_price(menu, item) that looks up `item` in the `menu`
# dictionary and RETURNS its price. If the item isn't on the menu, return 0.
# Hint: use menu.get(item, 0) so a missing item doesn't crash.
def get_price(menu, item):
    return menu.get(item, 0)


# TODO 3: Write count_words(words) that takes a LIST of words and RETURNS a
# dictionary mapping each word to how many times it appears.
# Example: count_words(["a", "b", "a"]) -> {"a": 2, "b": 1}
def count_words(words):
    counts = {}
    # Hint: loop over words; counts[word] = counts.get(word, 0) + 1
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts


if __name__ == "__main__":
    print("make_person('Sam', 30) =", make_person("Sam", 30))
    menu = {"coffee": 3, "tea": 2}
    print("get_price(menu, 'tea') =", get_price(menu, "tea"))
    print("get_price(menu, 'cola') =", get_price(menu, "cola"))
    print("count_words(['a','b','a']) =", count_words(["a", "b", "a"]))
