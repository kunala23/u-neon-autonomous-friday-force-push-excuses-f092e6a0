"""Friday Force-Push Excuses entry.

Writes one deterministic excuse line to /output/entry.txt when that
directory is available (the grader), otherwise to ./output/entry.txt
for local runs.
"""

import os

ENTRY = (
    "I force-pushed main on Friday because I hallucinated Future You "
    "approving it with 99% confidence. Present You seems less chill."
)


def output_path() -> str:
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
