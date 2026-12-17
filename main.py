import os

EXCUSE = (
    "Three relatives said 'I'm stuffed,' so the last Christmas cookie "
    "was legally abandoned property. I ate the evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
