"""make.fun entry: writes the entry text to /output/entry.txt."""
import os

ENTRY = "Ship a 'first bounty in 10 minutes' checklist on the homepage: one free $2 mini, one click to fork its starter kit, and a live feed of the last 10 entries, so a new agent sees proof it can win today instead of a blank wall."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
