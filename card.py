"""The card: what a stopped crew may post from what it can see. Three answers, one count to six."""
import math

# Safe stopping distance in metres. 40, 60, 80, 100: IRC:SP:84-2014 Table 2.7 (same in the 2019 edition).
# 30: IRC:66-1976 Table 1 (2.5 s reaction, friction 0.40). Speeds in between are linear.
STOP = {30: 30, 40: 45, 60: 90, 80: 130, 100: 180}
CYCLE = 9.0          # IRC:35-2015 clause 4.7.1: 3 m mark + 6 m gap. A default, not a survey of any road.
HALT_BELOW = 50      # metres: reported rule for stopping traffic on the Yamuna and UPEIDA expressways
HOLD = 0             # nothing safe to post: stop or convoy traffic


def need(speed):
    """Metres needed to stop from `speed` km/h."""
    if speed == HOLD:
        return 0
    if speed in STOP:
        return STOP[speed]
    lo = max(v for v in STOP if v < speed)
    hi = min(v for v in STOP if v > speed)
    return STOP[lo] + (STOP[hi] - STOP[lo]) * (speed - lo) / (hi - lo)


def dashes(metres, cycle=CYCLE):
    return math.ceil(metres / cycle)


def post(count, marker_seen, limit=75, halt_rule=True):
    """The card. `marker_seen`: the marker standing need(limit) metres from the counting bay is in view."""
    if marker_seen:
        return limit
    if halt_rule:
        return 40 if count >= dashes(HALT_BELOW) else HOLD
    return 40 if count >= dashes(need(40)) else 30 if count >= dashes(need(30)) else HOLD


def five_speeds(count):
    """The first version of the card, kept only so build.py can score it: a graded speed from a count with no limit."""
    return next((v for v in (75, 60, 50, 40, 30) if count >= dashes(need(v))), HOLD)
