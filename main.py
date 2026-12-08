"""Exact 0/1 knapsack solver for a batch of cases.

Reads the single batch file from /input, writes one answer line per case
to /output.  Per case it picks the cheapest exact method among the four
bounds the task guarantees: all items fit, DP over capacities, DP over
values, or meet in the middle (with a Pareto-frontier fallback that the
bounds say is never needed).

Standard library only.  Fast paths: whole-file integer parse, tight list
comprehension DP transitions, chunked scans.
"""

import os
from bisect import bisect_right

INF = 1 << 62
CELL_CAP = 2000000


def dp_cap(items, cap):
    """DP over capacities: dp[c] = best value with weight exactly <= c."""
    dp = [0] * (cap + 1)
    for w, v in items:
        # A list comprehension beats map(max, ...) here by ~2.4x locally:
        # it avoids a per-element builtin call and a second iterator.
        dp[w:] = [x if x >= y + v else y + v for x, y in zip(dp[w:], dp)]
    return dp[cap]


def dp_val(items, cap, total_value):
    """DP over values: dp[v] = least weight achieving exactly value v."""
    dp = [INF] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        # Same comprehension form as dp_cap: ~1.8x faster than map(min, ...)
        # on the value-DP cases measured locally.
        dp[v:] = [x if x <= y + w else y + w for x, y in zip(dp[v:], dp)]
    # Largest value reachable within cap; scan top-down in C-level chunks.
    hi = total_value
    while True:
        lo = hi - 4095
        if lo < 0:
            lo = 0
        if min(dp[lo:hi + 1]) <= cap:
            for val in range(hi, lo - 1, -1):
                if dp[val] <= cap:
                    return val
        if lo == 0:
            return 0
        hi = lo - 1


def mitm(items, cap):
    """Meet in the middle for at most 30 items."""
    half = len(items) // 2
    first = items[:half]
    second = items[half:]
    sums_a = [(0, 0)]
    for w, v in first:
        sums_a += [(sw + w, sv + v) for sw, sv in sums_a]
    sums_b = [(0, 0)]
    for w, v in second:
        sums_b += [(sw + w, sv + v) for sw, sv in sums_b]
    sums_b.sort()
    bw = []
    bv = []
    best = -1
    for w, v in sums_b:
        if w > cap:
            continue
        if v > best:
            best = v
            bw.append(w)
            bv.append(v)
    ans = 0
    for w, v in sums_a:
        if w > cap:
            continue
        i = bisect_right(bw, cap - w) - 1
        if i >= 0:
            tot = v + bv[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, cap):
    """Exact Pareto-frontier method (fallback; the bounds rule it out)."""
    frontier = [(0, 0)]
    for w, v in items:
        cand = [(fw + w, fv + v) for fw, fv in frontier if fw + w <= cap]
        merged = sorted(frontier + cand)
        new = []
        best = -1
        for fw, fv in merged:
            if new and new[-1][0] == fw:
                # Same weight as the last kept pair: sorted order puts the
                # larger value last, so it replaces the dominated one.
                new[-1] = (fw, fv)
                best = fv
            elif fv > best:
                best = fv
                new.append((fw, fv))
        frontier = new
    return frontier[-1][1]


def solve_case(items, cap):
    """items: usable (weight <= cap, value > 0) pairs; returns the optimum."""
    n = len(items)
    if n == 0:
        return 0
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v
    c1 = n * cap
    c2 = n * total_v
    if c1 <= CELL_CAP and c1 <= c2:
        return dp_cap(items, cap)
    if c2 <= CELL_CAP:
        return dp_val(items, cap, total_v)
    if n <= 30:
        return mitm(items, cap)
    return pareto(items, cap)


def main(in_dir="/input", out_dir="/output"):
    names = os.listdir(in_dir)
    name = None
    for nm in names:
        if nm.endswith(".in"):
            name = nm
            break
    if name is None:
        name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    t = nums[p]
    p += 1
    out = []
    append = out.append
    for _ in range(t):
        n0 = nums[p]
        cap = nums[p + 1]
        p += 2
        items = []
        for _ in range(n0):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= cap and v:
                items.append((w, v))
        append(str(solve_case(items, cap)))
    stem = os.path.splitext(name)[0]
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
