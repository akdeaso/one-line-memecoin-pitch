import os
import sys

LINE = "SnailFi ($SNAIL) is the only memecoin engineered to move so slowly your bags physically cannot dump before breakfast."
MAX_CHARS = 160


def validate(text):
    if not text or not text.strip():
        raise ValueError("line is blank")
    for ch in text:
        if ord(ch) < 32 or ord(ch) in (127, 133, 8232, 8233):
            raise ValueError(
                "line contains a control or line-separator character U+%04X" % ord(ch)
            )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("line contains a double space")
    if len(text) > MAX_CHARS:
        raise ValueError("line is over %d characters" % MAX_CHARS)
    return text


def main():
    try:
        line = validate(LINE)
    except ValueError as exc:
        print("refusing to write entry: %s" % exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
