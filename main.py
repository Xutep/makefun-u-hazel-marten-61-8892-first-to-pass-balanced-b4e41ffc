"""Balanced brackets checker.

Reads the single .in file from the input directory and writes one
verdict per line ("true" or "false", each followed by an LF) to the
matching .out file in the output directory.

Only the six bracket characters ( ) [ ] { } count; every other
character is ignored. A line is balanced when each opened bracket is
closed later on the same line by the matching kind, in reverse order
of opening. The empty line (and any line without brackets) is
balanced.

The work is done on raw bytes: the six brackets and the LF line
separator are all ASCII, and no byte of a multi-byte UTF-8 sequence
can equal an ASCII byte, so byte-level scanning gives exactly the
character-level answer for valid UTF-8 input (BOM, NUL and other
control characters are simply non-bracket bytes). Lines end at LF
and nowhere else, so other separators (vertical tab, form feed,
U+0085, U+2028, ...) stay inside their line.
"""

import os

# Bytes kept by the filter: LF plus the six brackets.
_KEEP = b"\n()[]{}"
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

_OPENERS = b"([{"
# Closer byte -> the opener byte it must match.
_MATCHES = {41: 40, 93: 91, 125: 123}


def line_is_balanced(brackets):
    """True when the bracket bytes of one line nest correctly."""
    stack = bytearray()
    for byte in brackets:
        if byte in _OPENERS:
            stack.append(byte)
        elif stack and stack[-1] == _MATCHES[byte]:
            stack.pop()
        else:
            return False
    return not stack


def solve(data):
    """Return the output bytes for the whole input file content."""
    if not data:
        return b""
    # Drop everything except brackets and LFs, then split on LF.
    # The file ends with an LF, so the split leaves one trailing
    # empty piece that is not a line; drop exactly that one piece.
    # Empty lines elsewhere (including a last empty line, which
    # ends the file with two LFs) survive as empty pieces.
    filtered = data.translate(None, _DELETE)
    lines = filtered.split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    verdicts = [
        b"true" if line_is_balanced(line) else b"false" for line in lines
    ]
    return b"\n".join(verdicts) + b"\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[: -len(".in")] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
