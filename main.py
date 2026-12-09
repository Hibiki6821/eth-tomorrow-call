import os

TEXT = 'ETH tomorrow: $1,368 low before any bounce. FOMC hands the algos a headline to sell and CPI finishes it; $1,400 is a round number stops lean on, not support. Invalidation: daily close above $1,468.'


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
