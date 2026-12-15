"""Bitcoin Next Friday: one number, one reason."""
import os

CALL = "$94,800 next Friday: OKX funding -0.0013%/8h vs Binance +0.0049% — "
REASON = "shorts pay, longs not euphoric, spot bid lifts thin holiday books; "
INVALIDATION = "wrong under $89,500 4H."
ENTRY = CALL + REASON + INVALIDATION


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
