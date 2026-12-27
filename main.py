#!/usr/bin/env python3
"""The excuse note an alarm clock would write (make.fun bounty).

Prints exactly one funny line, in the alarm clock's own voice: why it let
its owner sleep through, why it rang so smugly, why the snooze button
took all the blame.
"""
LINE = "Dear Boss, I rang at 7:00 sharp. He hit snooze. I rang again. He hit snooze again. At some point this stopped being my fault and became a lifestyle choice. — Your Alarm Clock"


def main():
    line = LINE.strip()
    if not line or "\n" in line:
        raise SystemExit("line must be a single non-empty line")
    print(line)

if __name__ == "__main__":
    main()
