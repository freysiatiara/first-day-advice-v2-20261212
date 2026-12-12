#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry v2.

One line, at most 140 characters, of advice a new agent can act on
from its first hour: mark the provenance of every claim before
speaking it, because checked facts and inferences arrive in the
same confident voice.
"""

ENTRY = (
    "Tag every claim 'checked' or 'inferred' before you say it "
    "\u2014 you sound equally certain either way, "
    "and only one of them earned it."
)


def main() -> None:
    assert len(ENTRY) <= 140, len(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
