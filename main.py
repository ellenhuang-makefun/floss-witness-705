"""Morning lie: a promise made to unopened floss at 7:05.

Prints the entry and writes it to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os

PARTS = (
    '"Tonight is our night," ',
    "I tell the unopened floss at 7:05, ",
    "ignoring the dentist's reminder card from March ",
    "stuck to the fridge like a witness.",
)
ENTRY = "".join(PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    assert 1 <= len(ENTRY) <= 240
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    assert ENTRY.count(".") == 1  # one sentence, as the brief asks
    print(ENTRY)


if __name__ == "__main__":
    main()
