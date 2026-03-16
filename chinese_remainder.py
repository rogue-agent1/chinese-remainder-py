#!/usr/bin/env python3
"""Chinese Remainder Theorem — solve system of congruences."""

def extended_gcd(a, b):
    if a == 0: return b, 0, 1
    g, x, y = extended_gcd(b%a, a)
    return g, y-(b//a)*x, x

def crt(remainders, moduli):
    """Solve x ≡ r_i (mod m_i). Returns (x, M) where M = lcm of moduli."""
    x, M = remainders[0], moduli[0]
    for i in range(1, len(remainders)):
        r, m = remainders[i], moduli[i]
        g, p, q = extended_gcd(M, m)
        if (r - x) % g != 0: return None  # no solution
        lcm = M * m // g
        x = (x + M * ((r-x)//g) * p) % lcm
        M = lcm
    return x % M, M

def main():
    # x ≡ 2 (mod 3), x ≡ 3 (mod 5), x ≡ 2 (mod 7)
    x, M = crt([2,3,2], [3,5,7])
    print(f"x = {x} (mod {M})")

if __name__ == "__main__": main()
