import os

# One exact number, one concrete flow reason.
LINE = "$46,850 next Friday: the $571M ETF inflow week already reversed into $238M of Thu-Fri outflows after the Fed's hawkish dots, so $50K stays a ceiling, not support."

def main():
    print(LINE)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

if __name__ == "__main__":
    main()
