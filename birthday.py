"""The birthday problem, exactly: shared days, the group size for a target chance, and near matches.

Everything is kept as fractions until you ask for a float, so 23 people really is the first size past a half.
"""
from fractions import Fraction
from math import comb


def p_shared(people, days=365):
    """Chance that at least two of the people share a day, as an exact fraction."""
    if people < 0 or days < 1:
        raise ValueError("people >= 0 and days >= 1")
    different = Fraction(1)
    for k in range(people):
        different *= Fraction(max(days - k, 0), days)
    return 1 - different


def people_needed(target=Fraction(1, 2), days=365):
    """The smallest group in which a shared day has at least the target chance."""
    if not 0 < target <= 1:
        raise ValueError("target must be above 0 and at most 1")
    different, people = Fraction(1), 0
    while 1 - different < target:
        different *= Fraction(max(days - people, 0), days)
        people += 1
    return people


def p_shares_with_you(others, days=365):
    """Chance that at least one of the others has your day: a different, much smaller number."""
    return 1 - Fraction(days - 1, days) ** others


def expected_shared_pairs(people, days=365):
    """Expected number of pairs with the same day."""
    return Fraction(comb(people, 2), days)


def p_within(people, gap=1, days=365):
    """Chance that some two people have days at most `gap` apart, on a year that wraps round.

    Counted exactly: choose which days are used so that no two are within the gap, then assign them.
    """
    if people < 2:
        return Fraction(0)
    spread = gap + 1                                   # each person blocks this many days going forwards
    if people * spread > days:
        return Fraction(1)
    # circular arrangements of `people` chosen days out of `days`, any two more than `gap` apart
    ways = Fraction(days, days - people * gap) * comb(days - people * gap, people)
    apart = ways * _factorial(people)
    return 1 - Fraction(apart, days ** people)


def _factorial(n):
    out = 1
    for k in range(2, n + 1):
        out *= k
    return out


if __name__ == "__main__":
    print(float(p_shared(23)), people_needed())                    # 0.5072972343..., 23
    print(people_needed(Fraction(99, 100)))                        # 57
    print(float(p_shares_with_you(22)), float(expected_shared_pairs(23)))
    print(float(p_within(14, 1)), float(p_within(7, 3)))
