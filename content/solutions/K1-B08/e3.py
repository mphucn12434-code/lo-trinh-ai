def central_diff(f, x, h):
    """Đạo hàm gần đúng của f tại x bằng sai phân trung tâm với bước h."""
    return (f(x + h) - f(x - h)) / (2 * h)


def forward_diff(f, x, h):
    """Đạo hàm gần đúng của f tại x bằng sai phân tiến với bước h."""
    return (f(x + h) - f(x)) / h


def cube(x):
    return x ** 3


def square(x):
    return x ** 2


if __name__ == "__main__":
    exact = 12
    err_central = abs(central_diff(cube, 2, 1e-4) - exact)
    err_forward = abs(forward_diff(cube, 2, 1e-4) - exact)
    assert err_central < 1e-6
    assert err_central < err_forward
    assert abs(central_diff(square, 3, 1e-4) - 6) < 1e-6
    print("OK")
