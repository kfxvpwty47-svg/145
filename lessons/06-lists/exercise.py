# Lesson 06 — Lists
#
# Write these functions. Check:  python3 check.py 06
# ---------------------------------------------------------------

# TODO 1: Write average(numbers) that RETURNS the average (mean) of a list of
# numbers. Example: average([2, 4, 6]) -> 4.0
# Hint: sum(numbers) / len(numbers)
def average(numbers):
    return sum(numbers) / len(numbers)


# TODO 2: Write largest(numbers) that RETURNS the biggest number in the list.
# Example: largest([3, 9, 2]) -> 9.  (You may use the built-in max().)
def largest(numbers):
    return max(numbers)


# TODO 3: Write add_item(items, new_item) that adds new_item to the end of the
# list `items` and RETURNS the updated list.
# Example: add_item(["a", "b"], "c") -> ["a", "b", "c"]
def add_item(items, new_item):
    items.append(new_item)
    return items


# TODO 4: Write count_above(numbers, threshold) that RETURNS how many numbers
# in the list are strictly greater than threshold.
# Example: count_above([10, 20, 30], 15) -> 2
def count_above(numbers, threshold):
    count = 0
    # Hint: loop through numbers; if a number > threshold, count += 1
    for number in numbers:
        if number > threshold:
            count += 1
    return count


if __name__ == "__main__":
    print("average([2, 4, 6]) =", average([2, 4, 6]))
    print("largest([3, 9, 2]) =", largest([3, 9, 2]))
    print("add_item(['a','b'], 'c') =", add_item(["a", "b"], "c"))
    print("count_above([10,20,30], 15) =", count_above([10, 20, 30], 15))
