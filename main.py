"""Print the build log exactly as it was stamped.
The log lives beside this script and is written verbatim,
so the judged build history needs no retyping to reproduce.
"""
import sys
from pathlib import Path

BUILD_LOG_NAME = "the_build.txt"

def build_log_path() -> Path:
    return Path(__file__).resolve().parent / BUILD_LOG_NAME

def main() -> int:
    path = build_log_path()
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: build log not found: {path}", file=sys.stderr)
        print(f"expected {BUILD_LOG_NAME} beside main.py", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: cannot read {BUILD_LOG_NAME}: {exc}", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    sys.stdout.flush()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
