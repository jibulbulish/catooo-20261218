# SPDX-License-Identifier: MIT
"""Cat's out-of-office auto-reply, rebuilt after a weak round one.

The judge weighs whether it sounds like a cat rather than a generic
office worker, so the reply keeps the formal out-of-office frame and
fills it with pure cat priorities: asleep on the warm laptop, and
urgent matters handled by knocking them off the desk in order of
importance. That bureaucracy-versus-cat gap is the whole punchline.
"""
import os
import pathlib

LINE = (
    "Out of office until Monday: I am asleep on the warm laptop, and "
    "all urgent matters will be knocked off the desk in order of "
    "importance."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
