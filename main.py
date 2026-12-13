import sys
import hashlib

# Each input line is one file's content. The "\n" that ends the line is NOT part of it.


def hash_blob(content):
    """Return the 40-char hex SHA-1 git assigns to `content` (bytes) as a blob."""
    # TODO: build the header "blob <byte length>" followed by ONE zero byte,
    #       SHA-1 the header followed by the content, return the hex digest.
    return ""


def main():
    data = sys.stdin.buffer.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # the newline that ends the last line, not a blank line
    sys.stdout.write("".join(hash_blob(line) + "\n" for line in lines))


if __name__ == "__main__":
    main()
