"""Grader for Lesson 01. Run via:  python3 check.py 01"""
import os, sys, io, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))


def load_exercise():
    """Import exercise.py while capturing everything it prints."""
    spec = importlib.util.spec_from_file_location(
        "ex01", os.path.join(HERE, "exercise.py"))
    module = importlib.util.module_from_spec(spec)
    captured = io.StringIO()
    old = sys.stdout
    sys.stdout = captured
    try:
        spec.loader.exec_module(module)
    finally:
        sys.stdout = old
    return module, captured.getvalue()


def fail(msg):
    print("Lesson 01 not passing yet:")
    print("HINT:", msg)
    sys.exit(1)


def main():
    try:
        module, output = load_exercise()
    except Exception as e:
        fail(f"Your code crashed with an error: {e!r}. Read the error, fix line by line.")

    if "Hello, World" not in output:
        fail('TODO 1: print the exact text  Hello, World  (capital H and W, with a comma).')

    fav = getattr(module, "favorite_language", None)
    if fav != "Python":
        fail('TODO 2: set  favorite_language = "Python"  (with quotes).')

    if output.count("Python") < 2:
        fail('TODO 3: use print(favorite_language) to display your variable (no quotes).')

    print("Lesson 01 passed!")
    sys.exit(0)


if __name__ == "__main__":
    main()
