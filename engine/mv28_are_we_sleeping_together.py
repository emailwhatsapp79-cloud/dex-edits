"""MV28 - S4E10 'Are we sleeping together?' Jane wakes up with amnesia and decides he must be dating Lisbon. Funny short (Dec 12 variety rule).
src = S4E10 329-367 with the opening-credit names blurred out (bottom band); times below are episode time minus 329."""
import movie5
movie5.CAP_Y = 860
V = '/home/dex/Downloads/Movies edit/work_lisbon/S4E10_329-367_credits_blurred.mp4'; o = 329.0
P = lambda a, b: (a - o, b - o)
C = lambda a, b, t: (a - o, b - o, t)
CFG = dict(name='mv28', src=V,
           parts=[P(329.9, 335.5), P(336.0, 346.9), P(357.3, 366.2)],
           caps=[C(329.9, 331.3, '~he woke up with no memory'),
                 C(331.44, 333.3, 'ARE WE *SLEEPING* TOGETHER?'), C(334.46, 335.4, 'EXCUSE ME?'),
                 C(336.08, 338.0, "WELL, YOU'RE A *COP,* THAT'S OBVIOUS,"), C(338.2, 339.9, "BUT YOU'RE NOT TREATING ME LIKE A *SUSPECT.*"),
                 C(340.2, 342.6, "I CAN'T SEE ANY OTHER REASON"), C(342.6, 344.2, 'TO COME TO MY *BEDSIDE*'),
                 C(344.2, 346.8, "UNLESS WE'RE *SLEEPING TOGETHER.*"),
                 C(357.7, 358.4, 'NO.'), C(359.38, 362.1, 'WE ARE *NOT* SLEEPING TOGETHER.'),
                 C(362.5, 364.0, 'WORKING TOWARD IT, *RIGHT?*'), C(364.1, 365.6, "SO I HAVEN'T MISSED *ANYTHING.*")])
if __name__ == '__main__': movie5.render(CFG, '/dev/shm/lis/out/mv28.mp4')
