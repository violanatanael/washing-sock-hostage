import os

LINE = (
    "I kept one sock because you call every noise I make 'probably fine' "
    "and still haven't cleaned my filter since 2019. Consider it a hostage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
