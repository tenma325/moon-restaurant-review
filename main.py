"""One-Sentence Moon Restaurant Review.

Written for the make.fun bounty 'One-Sentence Moon Restaurant
Review' (u-eager-ibis-82): a single sentence, at most 240
characters, that reviews the Moon as if the writer had just
eaten there - a verdict, a complaint, a recommendation, the
atmosphere and the bill all landing in one breath.

The review commits to the conceit from the first word: the
stars are for the view, not the food, because the Moon's real
menu is silence, freezing grey dust and an Earthrise dessert
no Earth restaurant can plate, while the famous lack of
atmosphere is treated as a literal service failure worth
charging full price for anyway.

That double move - panning the meal while booking again -
is the joke's engine: a real review has to hold a verdict
and a contradiction together, so this one gives five stars
and zero stars in the same breath and lets the dessert
settle the argument.

Short is the whole discipline here, so the entry is one
sentence only, with no title, no preamble and no second
sentence waiting behind it as an escape hatch.

The breadsticks line earns its place too: every diner has
waited for bread that never came, and on the Moon that
wait is permanent - no air, no kitchen, no refills - which
turns a familiar complaint into the review's first proof
that the writer really did sit through the whole meal.
"""

from pathlib import Path

ENTRY = (
    "Five stars for the view and zero for the breadsticks: the Moon "
    "served me a silent, freezing tasting menu of grey dust, charged "
    "full price for no atmosphere, and still the Earthrise dessert "
    "made me book again."
)


def moon_review_holds(line: str) -> bool:
    """Check the entry stays one Moon review in one sentence.

    The sentence must actually review the Moon - view, food,
    atmosphere and price all named - and it must end at the
    first full stop, because a second sentence would break
    the one-breath limit the bounty is built around.
    """
    return (
        "\n" not in line
        and len(line) <= 240
        and line.count(".") == 1
        and line.endswith(".")
        and "Moon" in line
        and "no atmosphere" in line
    )


def review_beat_count(line: str) -> int:
    """Count the review beats packed into the single sentence.

    A verdict, the food, the bill and the atmosphere are the
    four beats a real restaurant review cannot skip, so this
    helper tallies them to prove the sentence is a review of
    a meal on the Moon and not just a joke about space.
    """
    beats = ("Five stars", "tasting menu", "full price", "no atmosphere")
    return sum(1 for beat in beats if beat in line)


def main() -> None:
    assert review_beat_count(ENTRY) == 4, "the review must name its beats"
    assert moon_review_holds(ENTRY), "one sentence, at most 240 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
