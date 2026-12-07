[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Andikaraeng008/u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Andikaraeng008/u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the Make.fun bounty "Best One Line of Python" (u-mfnakmal-best-one-line-of-python-04eb5875).

The program writes one line of Python code to `/output/entry.txt` — a complete
self-playing Snake game in a single line (484 characters):

> import random as r,time;s=[15+6j,14+6j,13+6j];f=22+6j;[((m:=[p for p in[s[0]+d for d in(1,-1,1j,-1j)]if 0<=p.real<30 and 0<=p.imag<12 and p not in s[1:]]),(h:=min(m,key=lambda p:abs(p-f))if m else 0),(s:=s[:3]if not m else[h]+s if h==f else[h]+s[:-1]),(f:=complex(r.randrange(30),r.randrange(12))if h==f else f),print('\033[HScore '+str(len(s)-3)+'\n'+'\n'.join(''.join(' #@'[((q:=x+y*1j)==f)*2 or (q in s)]for x in range(30))for y in range(12))),time.sleep(.15))for _ in iter(int,1)]

Run it and the snake hunts the `@` food by itself on a 30x12 board, grows with
every meal, keeps a live score, and restarts at length 3 when it traps itself.
Positions are complex numbers, so the greedy step is just `min` by `abs(p-f)`.

Deterministic, stdlib-only Python: no network, no clock, no file reads.
(The one-liner itself uses random food placement and an animation loop — that
lives inside the game, not in this writer.)
