#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

One funny line written as a bug-report subject where the reporter
is obviously the one at fault. The strongest shape is the urgent
ticket that indicts its own author in the same breath: the app is
blamed for doing exactly what the reporter just told it to do.
Gemini candidates on 2026-12-18; final line rewritten by hand so
the deletion, the confirmation and the outrage share one line.
Hand-written 2026-12-18; checked locally.
Typing DELETE to confirm removes every last excuse.
"""
import os
from pathlib import Path

SUBJECT = ("URGENT BUG: app deleted all my files immediately after I "
           "clicked 'Yes, permanently delete all my files' and typed DELETE to confirm")


def review(subject):
    assert "\n" not in subject
    assert subject.startswith("URGENT BUG:")
    assert "permanently delete" in subject
    assert len(subject) <= 200
    return subject


def main():
    text = review(SUBJECT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
