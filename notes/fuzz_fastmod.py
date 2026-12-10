import importlib.util, inspect, random, time

PATH = "工作/fastmod.py"
spec = importlib.util.spec_from_file_location("fastmod", PATH)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
print("LOAD OK", PATH)

print("\n=== 顶层 ===")
names = sorted(x for x in dir(m) if not x.startswith("_"))
for name in names:
    obj = getattr(m, name)
    if inspect.isfunction(obj):
        try: sig = str(inspect.signature(obj))
        except Exception: sig = "(?)"
        print("  fn", name, sig)
    elif inspect.isclass(obj):
        print("  class", name)
        for mn, mo in inspect.getmembers(obj, inspect.isfunction):
            if not mn.startswith("_"):
                try: msig = str(inspect.signature(mo))
                except Exception: msig = "(?)"
                print("     .", mn, msig)
    else:
        print("  ", name, "=", repr(obj)[:100])

fns = []
for name in names:
    obj = getattr(m, name)
    if inspect.isfunction(obj):
        try:
            ps = [p for p in inspect.signature(obj).parameters.values()
                  if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)]
            req = [p for p in ps if p.default is p.empty]
            if len(req) == 2:
                fns.append((name, obj))
        except Exception:
            pass

print("\n=== 两参必需参数函数 ===", [n for n, _ in fns])

if not fns:
    print("\n=== 无两参候选，源码前 140 行 ===")
    src = open(PATH, encoding="utf-8").read().splitlines()
    for i, line in enumerate(src[:140], 1):
        print(f"{i:4d} {line}")
else:
    rng = random.Random(20261024)
    DS = [3, 5, 7, 11, 97, 1000003, 2**31 - 1, 2**32, 2**32 + 1, 7**19, 10**18 + 9, 2**61 - 1, 2**63 - 1]
    NS = [0, 1, 2, 10**18, 2**32 - 1, 2**32, 2**63, 2**64 - 1, 2**64 - 2, 12345678901234567890]
    cases = [(d, n) for d in DS for n in NS]
    cases += [(rng.randrange(3, 2**63), rng.randrange(0, 2**64)) for _ in range(5000)]
    cases += [(rng.choice(DS), rng.randrange(0, 2**64)) for _ in range(5000)]
    print(f"\n用例数 {len(cases)}")

    def run(f, order):
        bs = ts = bb = tb = 0
        first = None
        for d, n in cases:
            a, b = (n, d) if order == 0 else (d, n)
            try:
                got = f(a, b)
                ok = True
            except Exception as e:
                got = None
                ok = False
            exp = n % d
            match = ok and got == exp
            if n < d:
                ts += 1
                if not match: bs += 1
            else:
                tb += 1
                if not match: bb += 1
            if not match and first is None:
                first = (d, n, "EXC " + repr(got) if not ok else got, exp)
            return (bs, ts, bb, tb, first)
    for name, f in fns:
        print(f"\n--- {name} ---")
        res = []
        for order, tag in ((0, "f(n,d)"), (1, "f(d,n)")):
            bs, ts, bb, tb, first = run(f, order)
            print(f"  {tag}: n<d 不符 {bs}/{ts} ; n>=d 不符 {bb}/{tb}" + ("" if first is None else f"  首例 {first}"))
            res.append((bs + bb, order, ts + tb))
        res.sort()
        bad, order, tot = res[0]
        if bad == 0:
            for d in (1000003, 2**61 - 1):
                N = 50000
                xs = [rng.randrange(0, 2**64) for _ in range(2000)]
                t0 = time.perf_counter()
                for i in range(N):
                    if order == 0: f(xs[i % 2000], d)
                    else: f(d, xs[i % 2000])
                t1 = time.perf_counter()
                t2 = time.perf_counter()
                for i in range(N):
                    xs[i % 2000] % d
                t3 = time.perf_counter()
                print(f"  性能 d={d}: fn {t1-t0:.3f}s 内置% {t3-t2:.3f}s 内置/fn={(t3-t2)/(t1-t0):.2f}x")
        else:
            print("  ⚠︎ 两种顺序都不符，不做性能对比")
print("\nDONE")
