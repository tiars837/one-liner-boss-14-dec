"""One Line to Your Boss You'd Never Send.

Writes the single entry line to /output/entry.txt. The grader mounts
/output, so this clears only the contents of that directory and never
removes the directory itself.
"""

import os
import shutil

LINE = (
    "Your 6:03pm Friday 'quick question?' vanished until Monday, "
    "so no: I won't set my weekend on fire to warm your inbox."
)


def clear_contents(directory):
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be whitespace only"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(target, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
