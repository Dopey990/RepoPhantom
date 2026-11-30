"""RepoPhantom command-line entry point."""

import argparse

from repophantom.analyzer import RequestAnalyzer
from repophantom.models import SupportRequest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repophantom",
        description="Classify an incoming support request (local demo mode).",
    )
    parser.add_argument("subject", help="Short request subject")
    parser.add_argument("message", help="Full request message")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    result = RequestAnalyzer().analyze(
        SupportRequest(subject=args.subject, message=args.message)
    )
    print(f"Category:       {result.category.value}")
    print(f"Priority:       {result.priority.value}")
    print(f"Suggested team: {result.suggested_team}")
    print(f"Summary:        {result.summary}")


if __name__ == "__main__":
    main()
