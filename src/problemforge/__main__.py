"""CLI: python -m problemforge generate/verify/solve."""
import argparse
import sys
from .core import generate, solve, verify

def main() -> None:
    parser = argparse.ArgumentParser(description="Minimal verified problem generator")
    sub = parser.add_subparsers(dest="command", required=True)
    make = sub.add_parser("generate", help="print a seeded problem statement")
    make.add_argument("--seed", type=int, default=42)
    make.add_argument("--n", type=int, default=8)
    check = sub.add_parser("verify", help="random differential testing")
    check.add_argument("--trials", type=int, default=1000)
    check.add_argument("--seed", type=int, default=0)
    sub.add_parser("solve", help="read input from stdin")
    args = parser.parse_args()
    if args.command == "generate":
        sys.stdout.write(generate(args.seed, args.n).markdown())
    elif args.command == "solve":
        sys.stdout.write(solve(sys.stdin.read()))
    else:
        verify(args.trials, args.seed)
        print(f"Verified: {args.trials} randomized cases + fixtures")

if __name__ == "__main__":
    main()
