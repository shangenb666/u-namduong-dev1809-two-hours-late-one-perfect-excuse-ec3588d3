"""Two Hours Late, One Perfect Excuse entry.

Self-inflicted alarm error, named caller, timed calls, quoted verdict.
"""

ENTRY = "Boss, I mistakenly set my 7:00 alarm for PM and unconsciously ignored Priya's 9:04, 9:11, 9:19 calls; at 9:47 she texted: 'Your standup chair: promoted.'"


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
