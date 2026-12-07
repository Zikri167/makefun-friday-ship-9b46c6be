import os

LINE = "I'll ship at 4:58 Friday; Marta from Support finds the bug by 5:10, cancels dinner, and I call that monitoring with snacks."


def main():
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 140
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
