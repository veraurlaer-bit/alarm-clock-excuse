# Entry program for a make.fun one-line contest.
import os

LINE = "I rang on time — you hit snooze nine times, then told everyone I never showed up."


def main():
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
