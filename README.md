# The birthday problem in Python, exactly: 23 people, near matches and sharing with you

Most people know that you only need 23 people in a room before two of them probably share a birthday. However, I think the questions an interviewer asks next are the ones that actually catch you out, so I've written those as functions too, and all of them work in exact fractions (so you can be sure that 23 really is the first size past a half, with no rounding anywhere on the way).

```python
from birthday import p_shared, people_needed, p_shares_with_you, p_within
from fractions import Fraction

float(p_shared(23))                      # 0.5072972343...
people_needed()                          # 23
people_needed(Fraction(99, 100))         # 57
float(p_shares_with_you(22))             # 0.0586
float(p_within(14, gap=1))               # 0.5375
```

## The questions that come next

The first one is "what about sharing with you in particular?", and it's a very different number. With 22 other people in the room, the chance that one of them has your birthday is only about 5.9%, and you'd need 253 others before it passed a half. I may be wrong, but I think mixing those two questions up is the commonest mistake people make with this problem.

Then there's "how many for 99%?", which is 57. That's far fewer than most people guess, because the chance climbs very quickly once you're past 23. Also, you can ask about something that isn't a birthday at all. `people_needed(days=7)` gives 4 for the day of the week and `people_needed(days=1000)` gives 38.

The one that I find hardest is the near match, where you want two people whose birthdays are within a day of each other. `p_within(14, gap=1)` is 0.5375, so 14 people are enough for that (13 aren't quite, at 0.4829). For birthdays within a week of each other you only need 7 people. I counted this exactly by choosing days that are all far enough apart on a year that wraps round from December to January, and then dividing by all the ways there are.

`expected_shared_pairs(23)` is about 0.69, which I think is the quickest way to see why 23 is about right. There are 253 pairs among 23 people and each pair matches once in 365.

## Tests

You can run them with `python3 -m unittest test_birthday` and you'll only need the standard library. The main test uses tiny years of 2 to 6 days and goes through every possible assignment for up to 5 people, checking the shared chance, the expected pairs and the near matches against a straight count. There's also a simulation of 60,000 rooms of 23 people. Another test checks that a gap of 0 gives you back the ordinary problem for every group up to 59 people.

## More practice

If you'd like more questions like this one, I've written probability questions with worked answers at https://academicquant.co.uk/quant-questions-probability?utm_source=github&utm_medium=post&utm_campaign=github-birthday-problem

MIT licence.
