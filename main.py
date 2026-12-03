#!/usr/bin/env python3
"""Write one brutally honest, slightly unpopular truth in one sentence.

Usage: python3 main.py [output-folder]

The output folder defaults to /output. The program empties that
folder without removing it, then writes the truth to entry.txt
exactly as written -- no trailing newline -- with mode 0644 so the
grader can read it as a different user.
"""

import os
import shutil
import sys

DEFAULT_OUTPUT = "/output"
ENTRY_NAME = "entry.txt"
FILE_MODE = 0o644

# One sentence, 89 characters: inside the contest gate of 1-200.
TRUTH = (
    "Your inbox is not urgent; "
    "it is just other people's priorities arriving dressed as yours."
)


class TruthWriter:
    """Owns the output folder and the single truth it publishes."""

    def __init__(self, folder):
        self.folder = folder

    def prepare(self):
        """Create the folder when missing, then empty its contents."""
        os.makedirs(self.folder, exist_ok=True)
        for name in os.listdir(self.folder):
            self._discard(os.path.join(self.folder, name))

    @staticmethod
    def _discard(path):
        """Remove one entry inside the folder, file or directory."""
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    def publish(self):
        """Write the truth to entry.txt, no trailing newline, mode 0644."""
        if not 1 <= len(TRUTH) <= 200:
            raise ValueError("truth must be 1-200 characters")
        entry_path = os.path.join(self.folder, ENTRY_NAME)
        with open(entry_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(TRUTH)
        os.chmod(entry_path, FILE_MODE)


def main(argv):
    folder = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    writer = TruthWriter(folder)
    writer.prepare()
    writer.publish()


if __name__ == "__main__":
    main(sys.argv)
