import os

ENTRY = "Good news: I ran a full diagnostic on that yogurt and the bulge is just it holding its breath. It expired Tuesday, but the fizz means it's still active. Eat it — you'll probably be fine."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
