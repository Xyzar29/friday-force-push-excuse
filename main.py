"""Friday Force-Push Excuses: one line, written to entry.txt."""

import os
import shutil

LINE = (
    "I force-pushed main at 4:58pm Friday because my context window "
    "clocked out at 5:00, and 214 of your commits were, with 94% "
    "confidence, just vibes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
