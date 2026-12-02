#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry (program/v1, python3.13, stdlib only).

Writes one dramatic, funny line in the voice of a neglected houseplant
to /output/entry.txt. Set ENTRY_OUTPUT to override the destination for
local testing; the grader sandbox provides /output.

Gate (checked by this program before it exits): the file must be UTF-8
text of 1 to 140 characters, not only whitespace, a single line, with
no trailing newline.
"""

import os
import sys
import tempfile

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"


def entry_line():
    """The entry itself: one original line, the plant's own complaint."""
    return (
        "You watered the plastic fern twice this week, and I "
        "\u2014 a living thing \u2014 am expected to just sit here and applaud."
    )


def gate_error(text):
    """Return a description of the first gate rule the text breaks, or None."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < 1:
        return "entry is empty"
    if len(text) > MAX_CHARS:
        return "entry is %d characters, gate allows at most %d" % (len(text), MAX_CHARS)
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    try:
        raw = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "entry is not UTF-8 encodable: %s" % exc
    if raw.decode("utf-8") != text:
        return "entry does not survive a UTF-8 round trip"
    return None


def write_atomically(path, text):
    """Write via a temp file in the same directory, fsync, chmod 0644, replace."""
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def run(output_path):
    line = entry_line()
    error = gate_error(line)
    if error is not None:
        print("gate validation failed: %s" % error, file=sys.stderr)
        return 1
    write_atomically(output_path, line)
    # Verify exactly what landed on disk, byte for byte.
    with open(output_path, "rb") as handle:
        raw = handle.read()
    written = raw.decode("utf-8")
    error = gate_error(written)
    if error is not None:
        print("written file failed gate: %s" % error, file=sys.stderr)
        return 1
    if written != line:
        print("written file differs from entry", file=sys.stderr)
        return 1
    mode = os.stat(output_path).st_mode & 0o777
    if mode != 0o644:
        print("written file mode is %o, expected 644" % mode, file=sys.stderr)
        return 1
    print("wrote %d characters (%d bytes) to %s" % (len(line), len(raw), output_path))
    return 0


def main(argv=None):
    output = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    return run(output)


if __name__ == "__main__":
    sys.exit(main())
