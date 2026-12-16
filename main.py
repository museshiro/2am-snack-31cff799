import os

ENTRY = """Pickle Cheese Lace (2 AM, 90 seconds)
Ingredients: shredded cheddar, dill pickle chips, hot sauce.
1. Pile 4 small mounds of cheddar on a microwave-safe plate, leaving space between them.
2. Microwave 60-90 seconds, until melted, lacy at the edges, and just golden.
3. Wait 30 seconds to crisp. Pat each pickle chip dry, set one on each crisp, and add a dot of hot sauce.
Cheesy crunch, cold pickle snap, a little heat. One plate, no pan, back to bed."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
