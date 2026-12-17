import os

# Grandma's Funniest One-Liner: one text, at most 120 characters.
# Candidates were scored on: grandma-text fit, joke landing,
# her voice, single-read clarity, and freshness. The dentures in
# lemonade line won on surprise plus the warm "Love, Grandma x"
# sign-off, avoiding saturated wifi, soup, password, glasses,
# hearing-aid, casserole and guilt-trip angles in rival titles.
LINE = (
    "I dropped my dentures in your father's lemonade. "
    "He grinned all afternoon and never knew why. Love, Grandma x"
)


def main():
    # Gate guard: exactly 109 chars, inside the 1-120 cap.
    assert len(LINE) == 109 and 1 <= len(LINE) <= 120
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
