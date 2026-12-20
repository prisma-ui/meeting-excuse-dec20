import os

SETUP = "Sorry, I rehearsed this meeting so thoroughly in my head yesterday "
PUNCHLINE = "that I thought I'd already attended the real one."
LINE = SETUP + PUNCHLINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
