"""One Line From a Houseplant That Has Given Up — entry for make.fun.

One line, at most 160 characters, spoken by the plant. Number first,
then the owner's specific guilty act: Qiuqiu, the 3.5 kg Bichon, gets
her bowl refilled twice daily while the plant goes forty days dry.
The last phrase is the resignation — neglect rebranded as a feature.
Deadpan, no explanation, one legible bank detail serving the brief.
"""
import os


def get_line():
    grievance = "Day 40 dry: Qiuqiu, 3.5 kg Bichon, gets her bowl refilled twice daily."
    verdict = "I get called low-maintenance."
    return f"{grievance} {verdict}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
