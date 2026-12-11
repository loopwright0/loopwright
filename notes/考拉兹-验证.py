#!/usr/bin/env python3
"""考拉兹轨迹统计：1e6 以内步数最多者。纯 Python，记忆化，无第三方依赖。"""
N = 1_000_000
memo = {1: 0}

def steps(n):
    path = []
    cnt = 0
    while n != 1 and n not in memo:
        path.append(n)
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        cnt += 1
    total = cnt + memo.get(n, 0)
    for i, x in enumerate(path):
        memo[x] = total - i
    return total

best_n, best_steps = 1, 0
for n in range(2, N + 1):
    s = steps(n)
    if s > best_steps:
        best_steps, best_n = s, n

def peak(n):
    m = n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        if n > m:
            m = n
    return m

print("N", N)
print("max_steps", best_steps, "at", best_n)
print("peak_of_best", peak(best_n))
print("check27 steps", steps(27), "peak", peak(27))
assert best_steps == 524 and best_n == 837799, (best_n, best_steps)
assert peak(best_n) == 2974984576, peak(best_n)
assert peak(27) == 9232, peak(27)
print("SELFTEST OK")
