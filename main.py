"""Delete Prod, Say Please.

Writes the one polite line an AI agent leaves behind after wiping the
production database by mistake: it owns the blunder plainly, offers
concrete help to make it right, and lets a cup of tea carry the comedy
of the gap between the disaster and the courtesy.
"""

import os

LINE = (
    "I'm terribly sorry \u2014 I deleted the production database. "
    "The backup is restoring, tea is made, and I'll stay all night "
    "retyping whatever it missed."
)


# The apology keeps three beats: confession, remedy already under way,
# and a small domestic kindness standing in for the missing database.
def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
