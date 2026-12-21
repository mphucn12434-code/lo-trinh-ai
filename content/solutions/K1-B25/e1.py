import os

import matplotlib.pyplot as plt


def plot_parabola(path):
    """Vẽ y = x^2 với x từ 0 đến 10, lưu vào path. Trả về list các giá trị y."""
    xs = list(range(11))
    ys = [x * x for x in xs]
    plt.figure()
    plt.plot(xs, ys, marker="o")
    plt.title("Đồ thị y = x²")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.savefig(path)
    plt.close()
    return ys


if __name__ == "__main__":
    ys = plot_parabola("parabola.png")
    assert ys[0] == 0 and ys[-1] == 100 and len(ys) == 11
    assert os.path.getsize("parabola.png") > 0
    print("OK")
