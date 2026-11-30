"""Entrypoint script that writes a specific food combination review line to the designated output file."""
# Entry validated: output is 1-199 chars, one line, deterministic.

import os
import pathlib

LINE = "Crisp dill potato chips shoved inside a hot fudgy brownie offer an unapologetic crunch and saline shock that cures dessert fatigue instantly."


def main() -> None:
    # Prepare content with a single trailing newline
    content = LINE + "\n"

    # Validate content according to rules
    if not (1 <= len(content) <= 199 and content.strip()):
        raise ValueError("Content failed validation checks.")

    # Determine primary output directory
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    primary_dir = pathlib.Path(out_dir_env)
    primary_dir.mkdir(parents=True, exist_ok=True)

    primary_file = primary_dir / "entry.txt"
    primary_file.write_text(content, encoding="utf-8")

    # Best effort write to /output/entry.txt if primary is different
    default_dir = pathlib.Path("/output")
    if primary_dir.resolve() != default_dir.resolve():
        try:
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass

    # Print output path and character count
    print(str(primary_file))
    print(len(content))


if __name__ == "__main__":
    main()
