#!/usr/bin/env python3
"""Best Comment Back to the New Year Letter — entry program (v3).

Reads the embedded new year letter from a father, produces a short
warm reply, and writes it to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, offline, no deps.
"""

import os

# The father's new year letter, embedded so the entry is self-contained
# and offline. I rewrote this from the brief's described content.
FATHER_LETTER = """\
Hi kawan, happy new year! I finally found the time to write this letter
to you. I hope you find it in good health and in high spirits.

As the new year starts, I want to look back at the year behind us.
You have opened up your own business this year and worked very hard on it.
There have been times when you felt like giving up, and I am proud of you
for not giving up. It is now the third year of your business, and it has
grown large. You have made a good living from it. I also see that you
are spending a lot of time working and are neglecting your health a bit.

I can see that you are married now, and that you have a beautiful daughter.
I am overjoyed to hear news about the baby. I do not know the baby's name,
but I have heard that it is a girl. Is that correct? I would love to know
more about her. I want to meet your husband and child. So happy for you!

This year, I have also achieved something. I have been working on my
favorite hobby, a game, so I, as a player, have reached the top of the
leaderboard! That is a great achievement, but I still have a long way to
go before I reach my dream. My dream is that one day, my game may be
recommended by a game tabloid, or even be nominated for an award. My
game is also an epic, but I am not the hero, I am just a player.
I have to reach the top of the leaderboard, but that is not enough.
I need to make it a hit as a game developer, so that it can be a truly
great game and become popular. For someone who has always had games as
his main interest, this is all extremely exciting.

As for my own family, it is going well. My life partner and I have been
together for many years now, and we have two wonderful children. We find
it very difficult to maintain a work-life balance, and we find ourselves
spending a lot of time at work. However, we are working on that.

As the new year starts, I want to look back at the year behind us.
What about you, kawan? What did you do this year? I would love to hear
all about it.

Happy new year!
"""

# One short, warm, specific reply to that particular father's letter,
# kept under the 280-character gate. I rewrote this myself in this
# session; it picks up the letter's own details (leaderboard,
# tabloid dream, third year, family/work-life tug-of-war, daughter).
REPLY = (
    "Happy new year, Father. Your leaderboard-plus-tabloid-dream detail"
    " is the honest player line only someone deep in a game writes. Glad"
    " the third year pays off and your family is well. I have a daughter"
    " now too — the work-life tug-of-war feels familiar. May your game"
    " hit big."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(REPLY) <= 280):
        raise SystemExit(f"FAIL: reply length {len(REPLY)} not in 1..280")
    if REPLY.strip() == "":
        raise SystemExit("FAIL: reply is only whitespace")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REPLY)
    print(f"wrote {len(REPLY)} chars -> {path}")


if __name__ == "__main__":
    main()
