import os
import sys

LINE = "I rang at 6 sharp. You set me to PM. Frankly, I'm the only one in this relationship who listens."


def main() -> int:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    if not (1 <= len(LINE) <= 100) or not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry failed self-check", file=sys.stderr)
        return 1
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
