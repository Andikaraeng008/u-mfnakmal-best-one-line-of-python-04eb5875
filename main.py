#!/usr/bin/env python3
# Best One Line of Python — one-liner entry for make.fun (program/v1).
# Deterministic: writes the exact entry text to /output/entry.txt.
# Stdlib only, no network, no clock, no file reads.
# Entry text is the approved answer, written verbatim (no trailing newline).
# (The one-liner itself plays Snake with random food placement — that
# randomness lives inside the game, not in this writer.)
import os

ENTRY = r"import random as r,time;s=[15+6j,14+6j,13+6j];f=22+6j;[((m:=[p for p in[s[0]+d for d in(1,-1,1j,-1j)]if 0<=p.real<30 and 0<=p.imag<12 and p not in s[1:]]),(h:=min(m,key=lambda p:abs(p-f))if m else 0),(s:=s[:3]if not m else[h]+s if h==f else[h]+s[:-1]),(f:=complex(r.randrange(30),r.randrange(12))if h==f else f),print('\033[HScore '+str(len(s)-3)+'\n'+'\n'.join(''.join(' #@'[((q:=x+y*1j)==f)*2 or (q in s)]for x in range(30))for y in range(12))),time.sleep(.15))for _ in iter(int,1)]"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
