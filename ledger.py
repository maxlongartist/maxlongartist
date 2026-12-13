"""Rebuild single-token transfer totals from a caller-selected chain tip."""
from collections import Counter
from typing import NamedTuple


class Block(NamedTuple):
    parent: str | None
    # (transaction identifier, log index, sender, receiver, integer units)
    logs: list[tuple[str, int, str, str, int]]


def replay(blocks, tip):
    seen = set()
    delta = Counter()
    volume = 0
    while tip is not None:
        if tip in seen or tip not in blocks:
            raise ValueError("Incomplete or cyclic ancestry")
        seen.add(tip)
        block = blocks[tip]
        unique = {}
        for tx, index, src, dst, units in block.logs:
            if type(units) is not int or units < 0:
                raise ValueError("Invalid token amount")
            event = (src, dst, units)
            if unique.setdefault((tx, index), event) != event:
                raise ValueError("Conflicting log copies")
        for src, dst, units in unique.values():
            volume += units
            delta[src] -= units
            delta[dst] += units
        tip = block.parent
    return volume, dict(delta)


sample = {
    "root": Block(None, [("t1", 0, "A", "B", 10)] * 2),
    "stale": Block("root", [("t2", 0, "B", "C", 8)]),
    "chosen": Block("root", [("t3", 0, "B", "C", 3), ("t3", 1, "B", "D", 1)]),
}

if __name__ == "__main__":
    print("Raw units:", sum(log[-1] for b in sample.values() for log in b.logs))
    print("Selected volume and net changes:", replay(sample, "chosen"))
