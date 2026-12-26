"""Figures 1, 6 and 11 of METHODS_B.md at the state the page shows first (43 mph, 45 per cent, 202 lb).  python3 validation/truth/live.py"""
from headline import k4s
for mph in (42, 43, 44): print(mph, {k: round(v, 2 if v < 10 else 0) for k, v in k4s(mph, 45, 202).items()})
train = 770; engine = 308890/2000; tender = 158000/2000                    # short tons: train as the page says, tender loaded as printed
for grade in (.625,):
    ton = train+engine+tender
    for mph in range(20, 80):
        F = k4s(mph, 45, 202)['pull']*.9
        if F < ton*(20*grade+6): print('hill of %.1f per cent, %d tons in all: balance speed %d mph' % (grade, ton, mph)); break
