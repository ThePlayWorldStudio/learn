import random

P = 3137


def power_mod(base, exp, mod):
    """Быстрое возведение в степень: последовательное возведение в квадрат
    и умножение, mod берётся на каждом шаге."""
    result = 1
    base %= mod
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result


def is_primitive_root(g, p):
    """g - примитивный элемент, если степени g^1..g^(p-1) принимают
    все значения от 1 до p-1 (g^0 = g^(p-1) = 1)."""
    seen = set()
    for k in range(1, p):
        seen.add(power_mod(g, k, p))
    return len(seen) == p - 1


def find_primitive_root(p):
    for g in range(2, p):         
        if is_primitive_root(g, p):
            return g
    return None


def main():
    g = find_primitive_root(P)
    print(f"P = {P}")
    print(f"Примитивный элемент g = {g}")

    a = random.randint(2, P - 2)
    b = random.randint(2, P - 2)
    print(f"Секретный ключ Алисы a = {a}")
    print(f"Секретный ключ Боба   b = {b}")

    A = power_mod(g, a, P)
    B = power_mod(g, b, P)
    print(f"Открытый ключ Алисы A = g^a mod P = {A}")
    print(f"Открытый ключ Боба   B = g^b mod P = {B}")

    K_alice = power_mod(B, a, P)
    K_bob = power_mod(A, b, P)
    print(f"Секрет у Алисы K = B^a mod P = {K_alice}")
    print(f"Секрет у Боба   K = A^b mod P = {K_bob}")
    print("Секреты совпадают" if K_alice == K_bob else "ОШИБКА: секреты не совпадают")


if __name__ == "__main__":
    main()