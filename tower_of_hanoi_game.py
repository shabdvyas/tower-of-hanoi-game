#!/usr/bin/env python3
"""Tower of Hanoi — move the whole tower to the third peg, one disk at a time.

Features: 3-6 disks, full move validation (never place a larger disk on
a smaller one), move counter vs the optimal 2^n - 1, undo-free clean play.
Run:  python3 tower_of_hanoi_game.py
"""
import argparse
import sys

PEGS = ("A", "B", "C")


def render(pegs, n):
    width = 2 * n + 1
    print()
    for level in range(n - 1, -1, -1):
        row = ""
        for peg in pegs:
            disk = peg[level] if level < len(peg) else 0
            if disk:
                bar = "#" * (2 * disk - 1)
                row += f"{bar:^{width}} "
            else:
                row += f"{'|':^{width}} "
        print(row)
    print(" ".join(f"{p:^{width}}" for p in PEGS))


def main():
    parser = argparse.ArgumentParser(description="Tower of Hanoi — move the tower to peg C, never stacking a big disk on a small one.")
    parser.add_argument("--disks", type=int, choices=range(3, 7), default=3, help="Number of disks (3-6, default: 3)")
    args = parser.parse_args()
    n = args.disks
    pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    optimal = 2 ** n - 1
    moves = 0
    print(f"=== TOWER OF HANOI ({n} disks) ===")
    print(f"Move the tower from A to C. Optimal solution: {optimal} moves.")
    print("Enter a move like 'A C' (from peg, to peg). q to quit.")
    while pegs["C"] != list(range(n, 0, -1)):
        render([pegs[p] for p in PEGS], n)
        print(f"Moves: {moves}  |  Optimal: {optimal}")
        try:
            raw = input("Move (e.g. A C): ").strip().upper()
        except (EOFError, KeyboardInterrupt):
            print("\nGame aborted.")
            return
        if raw in ("Q", "QUIT"):
            print("Thanks for playing!")
            return
        parts = raw.replace(",", " ").split()
        if len(parts) != 2 or parts[0] not in PEGS or parts[1] not in PEGS:
            print("Enter two peg letters, e.g. 'A C'.")
            continue
        src, dst = parts
        if src == dst:
            print("Source and destination must differ.")
            continue
        if not pegs[src]:
            print(f"Peg {src} is empty.")
            continue
        disk = pegs[src][-1]
        if pegs[dst] and pegs[dst][-1] < disk:
            print(f"❌ Can't place disk {disk} on smaller disk {pegs[dst][-1]}!")
            continue
        pegs[src].pop()
        pegs[dst].append(disk)
        moves += 1
        print(f"Moved disk {disk}: {src} → {dst}")
    render([pegs[p] for p in PEGS], n)
    verdict = "🎯 Perfect — optimal solution!" if moves == optimal else f"({optimal} is optimal — try again for fewer moves!)"
    print(f"\n🏆 Tower complete in {moves} moves! {verdict}")


if __name__ == "__main__":
    main()
