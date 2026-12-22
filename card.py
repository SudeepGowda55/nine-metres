"""The dash card: how many whole lane dashes must be visible before a speed may be posted."""
import math

# Safe stopping distance in metres. 40, 60, 80, 100: IRC:SP:84-2014 Table 2.7 (same in the 2019 edition).
# 30: IRC:66-1976 Table 1 (2.5 s reaction, friction 0.40). Speeds in between are linear.
STOP = {30: 30, 40: 45, 60: 90, 80: 130, 100: 180}
CYCLE = 9.0          # IRC:35-2015 clause 4.7.1: 3 m mark + 6 m gap. A default, not a survey of any road.
SPEEDS = (75, 60, 50, 40, 30)
HOLD = 0             # nothing safe to post: hold traffic


def need(speed):
    """Metres needed to stop from `speed` km/h."""
    if speed == HOLD:
        return 0
    if speed in STOP:
        return STOP[speed]
    lo = max(v for v in STOP if v < speed)
    hi = min(v for v in STOP if v > speed)
    return STOP[lo] + (STOP[hi] - STOP[lo]) * (speed - lo) / (hi - lo)


def dashes(speed, cycle=CYCLE):
    return math.ceil(need(speed) / cycle)


def post(count, cycle=CYCLE, margin=0, limit=75):
    """Highest card speed for a dash count, never above the limit already in force."""
    n = count - margin
    return next((min(v, limit) for v in SPEEDS if n >= dashes(v, cycle)), HOLD)


def rows(cycle=CYCLE):
    return [{'speed': v, 'dashes': dashes(v, cycle), 'metres': dashes(v, cycle) * cycle, 'need': need(v)} for v in SPEEDS]
