dem = 0


def fib(n):
    global dem
    dem += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


def fib_nho(n, nho):
    global dem
    dem += 1
    if n in nho:
        return nho[n]
    nho[n] = n if n < 2 else fib_nho(n - 1, nho) + fib_nho(n - 2, nho)
    return nho[n]


if __name__ == "__main__":
    dem = 0
    assert fib(20) == 6765
    khong_nho = dem
    dem = 0
    assert fib_nho(20, {}) == 6765
    co_nho = dem
    print("không ghi nhớ:", khong_nho, "| có ghi nhớ:", co_nho)
    assert khong_nho == 21891
    assert co_nho == 39
    print("OK")
