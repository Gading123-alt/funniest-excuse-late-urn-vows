import os

LINE = (
    "Sorry, at 8:04 Mrs. Chen, 94, was renewing her vows to her husband's urn "
    "in my only driveway for the third time this year; reversing before "
    "'I do' felt like a second divorce."
)


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
