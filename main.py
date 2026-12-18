import os

LINE = (
    "Ruling from the family court: whoever brings the dumplings decides the "
    "holiday plan, and Mom has already been notified she wins either way."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
