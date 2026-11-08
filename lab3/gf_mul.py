KOEF = [148, 32, 133, 16, 194, 192, 1, 251, 1, 192, 194, 16, 133, 32, 148, 1]

def gf_mul(a: int, b: int) -> int:
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 0x100:
            a ^= 0x1C3 # x^8 + x^7 + x^6 + x + 1
        b >>= 1
    return result

def L_round(a: list[int]):
    result = 0
    for i in range(len(a)):
        result ^= gf_mul(KOEF[i], a[i])
    if len(a) < 16:
        return [result] + a
    return [result] + a[:-1]

if __name__ == "__main__":
    R = 0
    a = list(map(int, input().split()))
    print([hex(x) for x in reversed(a)])
    for _ in range(15):
        a = L_round(a)
        print([hex(x) for x in reversed(a)])