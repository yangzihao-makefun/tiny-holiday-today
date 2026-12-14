import os

# Tiny-holiday entry, 140 characters max.
# A holiday anyone can actually celebrate today
# with what is already in the kitchen: something
# warm, both hands, a window, one honest minute
# of doing nothing on purpose.
# Revision: one minute, exactly, is the ritual.
LINE = (
    "National Warm Mug Day: hold something warm with both "
    "hands, look out a window, do nothing for one minute."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
