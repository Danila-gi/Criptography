def transform_matrix_to_standart(S_10: list[list[int]]):
    S_16 = []
    for i in range(len(S_10)):
        S_16.append([int(x, 16) for x in S_10[i]])
    return S_16

def transform_matrix_to_hex(S_16: list[list[int]]):
    S_10 = []
    for i in range(len(S_16)):
        S_10.append([hex(x) for x in S_16[i]])
    return S_10

def shift_matrix(S_16: list[list[str]]):
    S_tetrads = []
    for i in range(len(S_16)):
        S_tetrads_i = []
        for j in range(len(S_16)):
            S_tetrads_i.append(S_16[i][j][-2])
            S_tetrads_i.append(S_16[i][j][-1])
        S_tetrads.append(S_tetrads_i)

    R_tetrads = []
    for i in range(1, len(S_tetrads) + 1):
        R_tetrads_i_0 = [x for x in S_tetrads[i - 1][i:]]
        R_tetrads_i_1 = [x for x in S_tetrads[i - 1][:i]]
        R_tetrads.append(R_tetrads_i_0 + R_tetrads_i_1)

    R_16 = []
    for i in range(len(R_tetrads)):
        R_16.append(["0x" + R_tetrads[i][j] + R_tetrads[i][j + 1] for j in range(0, len(R_tetrads[i]), 2)])
    return R_16

def print_matrix(S: list[list[any]]):
    for i in range(len(S)):
        print("\t".join([str(x) for x in S[i]]))

if __name__ == "__main__":
    n, m = list(map(int, input("Введите n, m: ").split()))
    S_10 = []
    for _ in range(n):
        S_i = list(map(int, input().split()))
        S_10.append(S_i)
    print("S_10:")
    print_matrix(S_10)

    S_16 = transform_matrix_to_hex(S_10)
    print("S_16:")
    print_matrix(S_16)

    R_16 = shift_matrix(S_16)
    print("R_16:")
    print_matrix(R_16)

    R_10 = transform_matrix_to_standart(R_16)
    print("R_10:")
    print_matrix(R_10)

