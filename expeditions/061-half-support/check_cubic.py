"""Rank-three subcodes in RM(3,6), via affine normalization of the first pair.
Only unions of size at most 16. No imported classification routines.
"""
from collections import Counter
from itertools import combinations
import json


def require(p, msg):
    if not p:
        raise ValueError(msg)


def span(basis):
    group = [0]
    for x in basis:
        group += [y ^ x for y in group]
    return group


def mask(points):
    return sum(1 << p for p in points)


def affdim(points):
    origin = points[0]
    group = {0}
    for x in points[1:]:
        if (x ^ origin) not in group:
            group |= {y ^ x ^ origin for y in group}
    return len(group).bit_length() - 1


def all_flats():
    planes = set()
    for i, j, k in combinations(range(1, 64), 3):
        if i ^ j != k:
            planes.add(tuple(sorted(span([i, j, k]))))
    require(len(planes) == 1395, "linear 3-flat count")
    flats = set()
    for plane in planes:
        remaining = set(range(64))
        while remaining:
            x = min(remaining)
            coset = {x ^ y for y in plane}
            remaining -= coset
            flats.add(mask(coset))
    require(len(flats) == 11160, "affine 3-flat count")
    return sorted(flats)


def orbit_checks():
    # Fix f,g independent minimum words. Their direction spaces meet
    # in dimension t. A displacement outside their sum means disjoint.
    flats = all_flats()
    f = mask(range(8))
    counts = {}
    for t in range(4):
        for disjoint in (False, True):
            if (t == 0 and disjoint) or (t == 3 and not disjoint):
                continue
            shift = 32 if disjoint else 0
            g = mask(x ^ shift for x in span([1, 2, 4][:t] + [8, 16, 32][:3-t]))
            require(g != f and g in flats, "normalized pair")
            require((f & g).bit_count() == (0 if disjoint else 2**t), "intersection")
            stats = Counter()
            for h in flats:
                union = f | g | h
                if h in (f, g, f ^ g) or union.bit_count() > 16:
                    continue
                words = span([f, g, h])
                weights = tuple(sorted(m.bit_count() for m in words[1:]))
                points = [x for x in range(64) if union >> x & 1]
                dimension = affdim(points)
                if dimension <= 4:
                    kind = "contained"
                elif dimension == 5 and weights == (8,)*6+(16,):
                    kind = "triangle"
                elif dimension == 5 and weights == (8,)*5+(12,)*2:
                    kind = "cross"
                else:
                    raise ValueError((t, disjoint, h, weights, dimension))
                if kind != "contained":
                    require(len(points) == 16, "exception support")
                    # Minimum words suffice for any putative rank-four extension.
                    require(all(m in words for m in flats if m & ~union == 0),
                            "extra minimum word in exceptional union")
                    # Count translation periods of the *whole vector map*.
                    periods = [z for z in range(64) if all(
                        all(((m >> x) ^ (m >> (x ^ z))) & 1 == 0
                            for x in range(64)) for m in (f,g,h))]
                    require(len(periods) == (4 if kind == "triangle" else 2),
                            "wrong common period dimension")
                stats[kind] += 1
            counts[f"direction_intersection_{t}_disjoint_{int(disjoint)}"] = dict(stats)
    return {"scope": "one representative per ordered pair orbit, every affine 3-flat as third word",
            "field": "binary affine six-space", "flats": len(flats),
            "third_words_scanned": len(flats)*len(counts), "qualified": counts}


if __name__ == "__main__":
    print(json.dumps(orbit_checks(), indent=2, sort_keys=True))
