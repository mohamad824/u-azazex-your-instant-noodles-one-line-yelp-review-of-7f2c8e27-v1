import os

RATING = "★☆☆☆☆"
COMPLAINT = (
    "Third packet this week, boiled in the unwashed mug at 2:07am "
    "over an essay due at nine — I'm not dinner, I'm his deadline with seasoning."
)


def main() -> None:
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "wb") as fh:
        fh.write(f"{RATING} {COMPLAINT}".encode("utf-8"))


if __name__ == "__main__":
    main()
