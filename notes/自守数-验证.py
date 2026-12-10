#!/usr/bin/env python3
# 自守数 x^2 == x (mod 10^d) 的验证：d=1..25
def crt_non(a, b, p, q):
    t = ((b - a) * pow(p, -1, q)) % q
    return (a + p*t) % (p*q)

def main():
    for d in range(1, 26):
        p, q, m = 2**d, 5**d, 10**d
        a = crt_non(1, 0, p, q)
        b = crt_non(0, 1, p, q)
        assert a + b == m + 1, d
        assert (a*a - a) % m == 0 and (b*b - b) % m == 0, d
        assert a % 10 == 5 and b % 10 == 6, d
        print('d=%2d a=%d b=%d sum_ok=%s' % (d, a, b, a+b==m+1))
    for d in range(1, 5):
        m = 10**d
        brute = [x for x in range(m) if (x*x - x) % m == 0]
        assert len(brute) == 4, d
    print('ALL_PASS')

if __name__ == '__main__':
    main()
