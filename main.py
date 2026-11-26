"""The Comment Above the Code.

Writes one line -- the comment a developer left above fragile
production code -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt).

Python 3 standard library only. No network access.
"""

import os

COMMENT = (
    "// Nobody knows what this does. It has survived three rewrites, "
    "two audits, and one very confident intern."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(COMMENT) <= MAX_CHARS:
        raise ValueError(
            f"comment must be 1-{MAX_CHARS} characters, got {len(COMMENT)}"
        )
    if not COMMENT.strip():
        raise ValueError("comment must not be whitespace-only")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    if output_dir.endswith(".txt"):
        output_path = output_dir
    else:
        output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(COMMENT + "\n")

    print(f"wrote {len(COMMENT)} characters to {output_path}")


if __name__ == "__main__":
    main()
