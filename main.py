"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one deterministic excuse line (at most 160 characters) to
/output/entry.txt, falling back to ./output/entry.txt when /output
is not writable (local runs).
"""

import os

# Deadpan sensor logic, a concrete Christmas-morning detail, and a
# peace-protocol punchline instead of the obvious battery gag.
EXCUSE = (
    "Sorry: at 06:04 my crumb sensor heard Dad rehearsing 'who ate "
    "the last mince pie?', so I ate the evidence and set the family "
    "peace protocol to no survivors."
)


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
