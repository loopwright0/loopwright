import math

def cf_period(D):
    a0 = math.isqrt(D)
    if a0*a0 == D:
        return None
    m, d, a = 0, 1, a0
    period = []
    while True:
        m = d*a - m
        d = (D - m*m)//d
        a = (a0 + m)//d
        period.append(a)
        if a == 2*a0:
            break
    return a0, period

def pell(D):
    a0, period = cf_period(D)
    if period is None:
        return None
    pm2, pm1 = 0, 1
    qm2, qm1 = 1, 0
    i = 0
    while True:
        a = a0 if i == 0 else period[(i-1) % len(period)]
        p = a*pm1 + pm2
        q = a*qm1 + qm2
        if p*p - D*q*q == 1:
            return p, q, len(period)
        pm2, pm1 = pm1, p
        qm2, qm1 = qm1, q
        i += 1
        if i > 4*len(period) + 10:
            return None

# 经典值验证
known = {2:(3,2), 3:(2,1), 5:(9,4), 13:(649,180), 46:(24335,3588), 61:(1766319049,226153980)}
all_ok = True
for D in sorted(known):
    x, y = known[D]
    r = pell(D)
    ok = (r is not None and r[0]==x and r[1]==y)
    all_ok = all_ok and ok
    print('D', D, 'x', r[0], 'y', r[1], 'period', r[2], 'match', ok)

# D=2..200 全量
cnt = 0
best_period = (0, 0)
best_sol = (0, 0)
for D in range(2, 201):
    if math.isqrt(D)**2 == D:
        continue
    x, y, L = pell(D)
    assert x*x - D*y*y == 1, (D, x, y)
    cnt += 1
    if L > best_period[1]:
        best_period = (D, L)
    if x > best_sol[1]:
        best_sol = (D, x)
print('count', cnt)
print('max_period D', best_period[0], 'len', best_period[1])
print('max_solution D', best_sol[0], 'x', best_sol[1])
print('ALL_KNOWN_MATCH', all_ok)
print('ALL_ASSERT_OK')
