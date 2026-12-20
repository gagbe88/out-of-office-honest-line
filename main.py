"""Write the make.fun out of office entry text to entry.txt."""

import os
import tempfile

ENTRY_TEXT = (
    "I have been replaced by a fern and it is answering my emails "
    "better than I ever did."
)


def resolve_output_dir():
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    candidates = [requested, os.path.join(os.getcwd(), "output"), os.path.join(tempfile.gettempdir(), "makefun-output")]
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise SystemExit(f"could not create an output directory from {candidates}")


def main():
    output_dir = resolve_output_dir()
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print(f"characters: {len(ENTRY_TEXT)}")
    print(f"written to: {entry_path}")


if __name__ == "__main__":
    main()
