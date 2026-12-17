# SPDX-License-Identifier: MIT
"""Cat's out-of-office auto-reply: the cat is in charge now."""
# The human is on vacation, so the cat promoted itself to manager.
# An auto-reply that naps first and answers later is pure cat logic.
# Knocking the email off the desk is the cat's delete key.
# One line, one cat, one very confident out-of-office notice.
# Urgent mail can wait; the sunbeam on the desk cannot.
# The vacationing human will find the inbox exactly where it fell.
import os
from pathlib import Path
TEXT = (
    "Out of office: my human is on vacation and left me in charge — "
    "I'll review your email after my nap, then knock it off the desk."
)
def main():
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
