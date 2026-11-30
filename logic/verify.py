#!/usr/bin/env python3
"""Exhaustive logical verification only; not a human playtest or layout check."""
import hashlib
import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
source = ROOT / "puzzle.json"
puzzle = json.loads(source.read_text())
parcels = puzzle["parcels"]
assert len(parcels) == len(set(parcels)) == 5
assert set(puzzle["digits"]) == set(parcels)
assert len(set(puzzle["digits"].values())) == 5
assert all(len(d) == 1 and d.isascii() and d.isdigit() for d in puzzle["digits"].values())
assert len(puzzle["roles"]) == 4

def holds(order, role):
    c = role["constraint"]
    if c["kind"] == "first":
        return order[0] == c["parcel"]
    if c["kind"] == "immediately_after":
        return order.index(c["parcel"]) == order.index(c["after"]) + 1
    raise ValueError(f"Unknown constraint kind: {c['kind']}")

orders = list(itertools.permutations(parcels))
assert len(orders) == 120

def solutions(roles):
    return [list(o) for o in orders if all(holds(o, role) for role in roles)]

full = solutions(puzzle["roles"])
assert full == [puzzle["expected_order"]], full
code = "".join(puzzle["digits"][name] for name in full[0])
assert code == puzzle["expected_code"]

removed = []
for role in puzzle["roles"]:
    remaining = [r for r in puzzle["roles"] if r["id"] != role["id"]]
    matches = solutions(remaining)
    assert len(matches) >= 2, (role["id"], matches)
    alternatives = [o for o in matches if o != full[0]]
    # Every recorded alternative breaks the omitted clue, and satisfies the other three.
    assert alternatives and all(not holds(o, role) for o in alternatives)
    removed.append({"omitted_role": role["id"], "solution_count": len(matches), "solutions": matches})

report = {
    "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
    "permutations_checked": len(orders),
    "all_clues_solution_count": len(full),
    "solution": full[0],
    "code": code,
    "leave_one_role_out": removed,
    "limits": "Exhaustive permutation verification of encoded rules only. AI-created and not playtested with people; no print-layout, reading-level, accessibility, enjoyment or duration validation."
}
(ROOT / "verification.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps(report, indent=2))
