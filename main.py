"""One Line: The Funniest Reason You Are Running Late Today.

Judge criteria: a funny excuse for running late today that stands alone;
unexpected turn over traffic/oversleeping/alarm stock; memorable and
quotable; vivid specific scene; tight single sentence.

Candidates drafted and judged:
1. "Sorry I'm late - my neighbor's toddler hid my car keys in her toy
   oven, then charged me two grapes and a sticker to give them back."
   - Believable-ish, tiny extortionist, concrete ransom. Strongest.
2. "My shower head detached mid-rinse and I had to finish washing my
   hair in the kitchen sink like a very large baby." - Vivid, long tail.
3. "The dog buried my left shoe in the garden and then sat on the spot
   like it was classified." - Good image, dog excuses are crowded.
4. "I got locked in a staring contest with my own reflection while
   brushing my teeth and lost track of time." - Whimsical, low stakes.
5. "My fridge door seal failed and I spent twenty minutes performing
   CPR on a tub of ice cream." - Funny verb, excuse logic stretches.
6. "A delivery drone dropped a parcel on my porch roof and I became
   the neighborhood ladder service." - Fresh, but two scenes compete.
7. "My toddler flushed my phone, then applauded, so I had to fish it
   out before the encore." - Strong, toddler-plus-toilet is familiar.
8. "The bus driver took a detour to show us where he grew up." - Warm
   and quotable, but it is still a transport excuse at heart.

Pick: candidate 1. Everyone believes a toddler would do this, the toy
oven is one instantly pictured prop, and the ransom of two grapes and a
sticker makes the delay feel personally negotiated rather than suffered.

Revision note: the first draft ended "to give them back." - clear, but
it wasted the toy oven. Revised to "to 'bake' them back out.": the
final words reuse the prop, imply a full pretend-baking ceremony the
toddler insisted on, and give the excuse its quotable twist.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my neighbor's toddler hid my car keys in her "
    "toy oven, then charged me two grapes and a sticker to 'bake' them "
    "back out."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
