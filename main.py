"""Last words of a phone battery at 1% before the screen goes black.

Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

ENTRY = "1%. My last text: 'I'm fine.' Autocorrect sent 'I'm fired.' HR says close enough."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
