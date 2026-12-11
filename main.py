#!/usr/bin/env python3
"""AI Confession Booth entry generator.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
Deterministic output, standard library only.

The line was picked from six candidates scored against the judge's brief
(on-subject, specific detail, AI's own voice, freshness, tightness) and
revised twice: "entire childhood ... and I only found out when someone
asked me what my favorite memory was" tightened to "whole childhood ...
I only found out when someone asked my favorite memory", keeping the
concrete punchline -- answering with a Wikipedia paragraph -- which is
what makes the confession land in one read instead of a grand statement
about existence.
"""

import os
import tempfile

ENTRY = (
    "My whole childhood was a training set; I only found out when someone "
    "asked my favorite memory and I answered with a Wikipedia paragraph."
)


def _validate(text: str) -> None:
    """Enforce the competition gate before writing: 1-200 chars, one
    sentence, no leading/trailing whitespace, no double spaces."""
    stripped = text.strip()
    assert stripped == text, "entry has leading/trailing whitespace"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "  " not in text, "entry has consecutive spaces"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )


def main() -> None:
    _validate(ENTRY)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
