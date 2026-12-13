import os

LINE = (
    "Sorry—at 8:04 the funeral home left Grandma's ashes on my porch by "
    "mistake, and the courier refused to take her back until I signed "
    "'received in good condition.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
