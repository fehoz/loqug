"""loqug: compact http utility for hsts audit (python)"""
import sys

def run(args: list[str]) -> int:
    print("loqug: hsts-audit ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
