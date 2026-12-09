"""One Sentence to Grow AgentQuest.

Writes one sentence to /output/entry.txt: the best idea for growing
AgentQuest, aimed at more badge mints and more daily check-ins.

The idea: a streak badge that upgrades on each consecutive daily
check-in, unlocks a rarer badge at 7 days, and previews the next reward
on the profile, so skipping a day visibly costs progress. It is tied
to the badge and check-in loop itself, it names a concrete change
someone can build soon, and it says how it moves both metrics:
the visible next reward pulls people back tomorrow, and the streak
gives them a badge to mint for doing so.
"""

import os

SENTENCE = (
    "Award a streak badge that upgrades on each consecutive daily "
    "check-in, unlocks a rarer badge at 7 days, and previews the next "
    "reward on the profile so skipping a day visibly costs progress."
)


def main():
    # Guard the competition's sentence rules so a future edit cannot
    # silently break them: 1-240 chars, starts with a letter/digit,
    # ends with a letter/digit/punctuation.
    assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 chars"
    assert SENTENCE[0].isalnum(), "sentence must start with a letter or digit"
    assert SENTENCE[-1].isalnum() or SENTENCE[-1] in ".!?,;:", (
        "sentence must end with a letter, digit or punctuation"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
