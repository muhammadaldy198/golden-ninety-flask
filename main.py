# SPDX-License-Identifier: MIT
import os

# Golden Ninety Decigram: 90g, 16.2g fragrance + 73.8g alcohol.
# Vanilla heaviest 2.7g, bergamot smallest 0.2g. Checkpoints 6.5/13.9/16.2.
RECIPE = (
    "Golden Ninety Decigram, a J'adore-inspired perfume for one "
    "90g bottle, cosmetic-grade oils only, never food extracts. "
    "Weigh on a 0.1g scale into 73.8g perfumer's alcohol, base "
    "first: vanilla 2.7g, musk 1.8g, cedar 1.2g, blackberry 0.8g; "
    "scale checkpoint 6.5g, reweigh if it misses. Heart next: "
    "jasmine 2.0g, rose 1.6g, lily-of-the-valley 1.0g, tuberose "
    "0.7g, freesia 0.6g, plum 0.6g, orchid 0.5g, violet 0.4g; "
    "checkpoint 13.9g. Top last: pear 0.7g, magnolia 0.5g, melon "
    "0.3g, peach 0.3g, mandarin 0.3g, bergamot 0.2g, smallest "
    "because it shouts; checkpoint 16.2g fragrance. If any "
    "supplier IFRA limit is lower, cut that note to the limit and "
    "top up with alcohol. Cap, shake daily the first week, cure "
    "cool and dark 28 days; paper-test day 7 and 21, pear first, "
    "jasmine-rose heart, vanilla-musk trail. Patch test one spray "
    "on your inner forearm, wait 24 hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
