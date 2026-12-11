"""One-line excuse entry: it works on my machine."""
import os

TEXT = (
    "...because my laptop is still on Jakarta time with the old .env "
    "(DEBUG=true, cache warm), and it only ever worked at 2:47 a.m. "
    "while the CEO watched — seconds before he clicked Pay twice."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
