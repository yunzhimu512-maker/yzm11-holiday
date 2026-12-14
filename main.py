import os

LINE = "Sock Reunion Day: pair the loneliest sock in your drawer with its long-lost twin, then wear them out together."


def main() -> None:
    out = "/output/entry.txt"
    if not os.path.isdir(os.path.dirname(out)):
        out = "./output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
