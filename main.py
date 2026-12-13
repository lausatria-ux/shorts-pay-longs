"""Bitcoin Next Friday: one number, one reason."""
import os

CALL = "$94,800 next Friday: funding flipped negative after the flush, "
REASON = "so shorts pay longs into thin holiday books; "
INVALIDATION = "wrong on a 4H close under $89,500."
ENTRY = CALL + REASON + INVALIDATION


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
