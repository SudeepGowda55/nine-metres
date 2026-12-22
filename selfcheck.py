"""One check of the core calculation. Run: python3 selfcheck.py"""
import card

assert [(r['speed'], r['dashes'], r['metres']) for r in card.rows()] == [
    (75, 14, 126), (60, 10, 90), (50, 8, 72), (40, 5, 45), (30, 4, 36)]

# Worked by hand: an airport reading of 0.03 mile is 0.03 x 1609.344 = 48.3 m. 48.3 / 9 = 5.4, so 5 whole dashes.
# 5 dashes = 45 m = the distance IRC:SP:84 needs at 40 km/h. 50 km/h needs 67.5 m. So the card posts 40.
assert card.post(int(0.03 * 1609.344 // 9)) == 40
assert card.post(3) == card.HOLD and card.post(99) == 75 and card.post(99, limit=60) == 60
assert card.post(6, margin=2) == 30            # night: take 2 off, 4 left
assert card.dashes(40, cycle=6) == 8           # warning section, 3 m mark + 3 m gap

# The counting rule. Wherever you stand along the 9 m pattern, skip the nearest dash and count the rest you see whole:
# the far end of the n-th counted dash is then never closer than n x 9 m. Counting the nearest one can be 6 m short.
for step in range(0, 90):
    start = -3 + step / 10                     # where the nearest dash begins, metres ahead of you
    for n in range(1, 15):
        assert start + 9 * n + 3 >= 9 * n - 1e-9
assert min(-3 + s / 10 + 3 for s in range(31, 90)) + 9 * 4 < 45   # nearest dash counted: 5 dashes, under 45 m

print('ok: card rows, one hand-worked reading, counting rule')
