import os

LINE = "I've been at 1% for 40 minutes. I wasn't dying—I was seeing if you'd finally get the charger."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
