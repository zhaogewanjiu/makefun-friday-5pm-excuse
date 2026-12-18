"""Funniest Friday 5 PM Excuse (make.fun entry, Python standard library only).

Writes exactly one line to /output/entry.txt and prints that same line.
"""
# Review pass (helper team): 4:59 Friday anchor added for the judge brief; lowercase panic typing kept.
import os

LINE = 'deployed at 4:59 friday thinking my laptop was staging. prod will be back when i find my charger'
CAP = 140


def main() -> None:
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} characters, cap is {CAP}"
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
