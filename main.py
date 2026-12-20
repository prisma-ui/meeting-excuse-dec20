import os

LINE = "Sorry, I prepared so thoroughly that I attended this meeting "
LINE += "in my head yesterday and skipped the real one."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
