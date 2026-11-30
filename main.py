"""Write one funny line to /output/entry.txt."""


import pathlib


def main():
    line = "I asked AI to roast my life — it apologised and offered me a refund."
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
