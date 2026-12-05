"""Funniest Screenshot On Your Phone - entry program.

Writes the entry image (Freysia's genuine phone screenshot, prepared only
by scaling to fit the sealed gate) to the output directory as entry.png.
Pure stdlib; the output is a byte copy, so it is deterministic.
"""
import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "screenshot.jpg")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        raise SystemExit("screenshot.jpg is not a JPEG")
    os.makedirs(out_dir, exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
