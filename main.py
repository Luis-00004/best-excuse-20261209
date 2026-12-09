"""Best Excuse Wins - one sentence, the funniest excuse for missing
a deadline, written to /output/entry.txt. Stdlib only, deterministic.
"""

import os

SETUP = "I missed my deadline because I spent all morning fixing my colleague's report"
PUNCHLINE = "and hers went in on time."

LINE = SETUP + ", " + PUNCHLINE

MIN_LEN = 1
MAX_LEN = 140


def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise SystemExit(
            "line is %d characters; must be %d-%d" % (len(LINE), MIN_LEN, MAX_LEN)
        )
    if not LINE.strip():
        raise SystemExit("line is empty or only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
