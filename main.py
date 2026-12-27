import os

# Only these six ASCII bytes matter.  Working on raw bytes means a BOM,
# NUL, emoji, look-alike brackets and every separator character other
# than LF are simply ignored, exactly as the brief requires.
BRACKETS = b"()[]{}"
DELETE = bytes(value for value in range(256) if value not in BRACKETS)
EXPECTED = {40: 41, 91: 93, 123: 125}


def line_is_balanced(line):
    # Iterative stack: a 10,800-deep nest cannot overflow anything.
    # translate() strips every non-bracket byte in C, so the Python
    # loop only ever walks bracket bytes (at most 40,000 per line).
    stack = bytearray()
    push = stack.append
    pop = stack.pop
    for byte in line.translate(None, DELETE):
        expected = EXPECTED.get(byte)
        if expected is not None:
            push(expected)
        elif stack and stack[-1] == byte:
            pop()
        else:
            return False
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    if not data:
        lines = []
    elif data.endswith(b"\n"):
        # Drop only the final LF that terminates the last line.  Any LF
        # before it still separates (possibly empty) lines, so a file
        # ending in two LFs keeps its trailing empty line.
        lines = data[:-1].split(b"\n")
    else:
        lines = data.split(b"\n")

    answers = [
        b"true" if line_is_balanced(line) else b"false" for line in lines
    ]
    output = b"\n".join(answers)
    if answers:
        output += b"\n"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(output)


if __name__ == "__main__":
    main()
