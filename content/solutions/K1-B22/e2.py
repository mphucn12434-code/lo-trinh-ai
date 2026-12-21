def count_a(n):
    steps = 0
    i = n
    while i > 1:
        i = i // 2
        steps += 1
    return steps


def count_b(n):
    steps = 0
    for i in range(n):
        for j in range(i, n):
            steps += 1
    return steps


def count_c(n):
    steps = 0
    for i in range(n):
        steps += 1
    for i in range(2 * n):
        steps += 1
    return steps


def count_d(n):
    steps = 0
    for i in range(n):
        j = 1
        while j < n:
            j = j * 2
            steps += 1
    return steps


if __name__ == "__main__":
    assert count_a(1024) == 10
    assert count_b(100) == 5050
    assert count_c(100) == 300
    assert count_d(64) == 384
    assert count_a(2 ** 20) == 20                 # n gấp 1024 lần, số bước chỉ gấp đôi
    assert count_b(200) / count_b(100) > 3.9      # n gấp đôi, số bước gấp gần 4
    print("OK")
