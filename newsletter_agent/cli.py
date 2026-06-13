"""Command-line entry point for the newsletter agent.

Examples:
    python -m newsletter_agent.cli preview      # generate + save HTML, don't send
    python -m newsletter_agent.cli send         # generate + email to recipients
    python -m newsletter_agent.cli send --topic "AI governance for boards"
"""

from __future__ import annotations

import argparse
import sys

from .config import Config, ConfigError
from .pipeline import run


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="newsletter-agent",
        description="Discover the latest AI material for leaders, beautify it, and email it.",
    )
    parser.add_argument(
        "command",
        choices=["preview", "send"],
        help="preview = generate and save HTML only; send = also email recipients",
    )
    parser.add_argument(
        "--topic",
        help="Override the research focus for this run.",
    )
    parser.add_argument(
        "--recipients",
        help="Path to a recipients JSON file (defaults to config/recipients.json).",
    )
    args = parser.parse_args(argv)

    try:
        cfg = Config.load(recipients_path=args.recipients)
    except ConfigError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2

    if args.topic:
        cfg.topic = args.topic

    try:
        result = run(cfg, send=(args.command == "send"))
    except Exception as exc:  # surface a clean message, non-zero exit for CI
        print(f"Failed: {exc}", file=sys.stderr)
        return 1

    print(f"\nDone. Subject: {result.subject}")
    print(f"HTML: {result.html_path}")
    if result.sent:
        print(f"Emailed to {result.sent} recipient(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
