import random, sys
sys.path.insert(0, "工作")
from fastmod import FastMod, WORD64

rng = random.Random(20261024)

total_cases = 0
total_bad = 0
guard_fail = 0
worst = []

boundaries = [2, 3, 10, 1000, 1 << 16, 1 << 32, 1 << 64]

for trial in range(120):
    dbits = rng.randint(1, 64)
    d = rng.getrandbits(dbits) + 1
    max_n = rng.choice(boundaries)
    fm = FastMod(d, max_n)

    ns = set()
    ns.add(0)
    ns.add(1)
    ns.add(max_n - 1)
    ns.add(min(d, max_n - 1))
    ns.add(min(d + 1, max_n - 1))
    ns.add(min(d - 1, max_n - 1))
    for _ in range(30):
        ns.add(rng.randrange(0, max_n))
    for _ in range(10):
        ns.add(rng.getrandbits(64) % max_n)

    bad = 0
    for n in ns:
        if n < 0 or n >= max_n:
            continue
        total_cases += 1
        if fm.reduce(n) != n % d:
            bad += 1
    total_bad += bad
    if bad:
        worst.append((d, max_n, fm.F, fm.e, bad, len(ns)))

    # 越界保护：n >= max_n 必须抛 ValueError
    if max_n > 1:
        try:
            fm.reduce(max_n)
            guard_fail += 1
        except ValueError:
            pass
    try:
        fm.reduce(-1)
        guard_fail += 1
    except ValueError:
        pass

print(f"fuzz  trial=120  cases={total_cases}  bad={total_bad}  guard_fail={guard_fail}")
for w in worst[:8]:
    print("  BAD d=%d max_n=%d F=%d e=%d bad=%d/%d" % w)

# 再补一组：在固定 d 上暴力穷举小 n，确保不是采样漏掉
print("-" * 60)
exhaust_bad = 0
exhaust_cases = 0
for d in [1, 2, 3, 5, 7, 11, 13, 31, 97, 1009, 65537]:
    fm = FastMod(d, max_n=4096)
    for n in range(0, 4096):
        exhaust_cases += 1
        if fm.reduce(n) != n % d:
            exhaust_bad += 1
print(f"exhaust d in [1,2,3,5,7,11,13,31,97,1009,65537], n in [0,4096) -> cases={exhaust_cases} bad={exhaust_bad}")

ok = (total_bad == 0 and guard_fail == 0 and exhaust_bad == 0)
print("VERDICT", "PASS" if ok else "FAIL")
raise SystemExit(0 if ok else 1)
