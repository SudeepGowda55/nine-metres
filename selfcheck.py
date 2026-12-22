"""One check of the core calculation. Run: python3 selfcheck.py"""
import card

assert card.need(75) == 120 and card.dashes(card.HALT_BELOW) == 6      # the marker distance and the count

# Worked by hand: an airport reading of 0.03 mile is 0.03 x 1609.344 = 48.3 m. 48.3 / 9 = 5.4, so 5 whole dashes.
# Five dashes prove only 45 m, so 50 m is not confirmed and the halt rule applies. 0.06 mile is 96.6 m: 10 dashes, post 40.
assert card.post(int(0.03 * 1609.344 // 9), False) == card.HOLD
assert card.post(int(0.06 * 1609.344 // 9), False) == 40
assert card.post(6, False) == 40 and card.post(99, False) == 40        # no marker in view: never the full limit
assert card.post(13, True) == 75 and card.post(6, True, limit=60) == 60
assert [card.post(n, False, halt_rule=False) for n in (3, 4, 5)] == [card.HOLD, 30, 40]
assert card.need(40) <= card.HALT_BELOW                                # 40 can stop inside the six dashes counted

# The counting rule, for a crew standing still. Wherever you stop along the 9 m pattern, skip the nearest dash and count
# the rest you see whole: the far end of the n-th counted dash is never closer than n x 9 m. Counting the nearest one can
# be 6 m short. A moving crew passes dashes while it counts, so none of this holds for a moving vehicle.
for step in range(0, 90):
    start = -3 + step / 10                     # where the nearest dash begins, metres ahead of you
    for n in range(1, 15):
        assert start + 9 * n + 3 >= 9 * n - 1e-9
assert min(-3 + s / 10 + 3 for s in range(31, 90)) + 9 * 5 < 50        # nearest dash counted: 6 dashes, under 50 m

print('ok: card answers, two hand-worked readings, counting rule for a stopped crew')
