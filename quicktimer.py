#!/usr/bin/env python3
"""quicktimer – a minimal countdown timer.

Usage:
    python quicktimer.py <seconds>

The timer updates the same line each second until it reaches zero.
"""
import sys
import time

def main():
    if len(sys.argv) != 2:
        print("Usage: python quicktimer.py <seconds>")
        sys.exit(1)
    try:
        total = int(sys.argv[1])
        if total < 0:
            raise ValueError
    except ValueError:
        print("Error: <seconds> must be a non‑negative integer.")
        sys.exit(1)
    for remaining in range(total, -1, -1):
        print(f"\r{remaining:3d} second(s) remaining", end="", flush=True)
        time.sleep(1)
    print("\nDone!")

if __name__ == "__main__":
    main()
