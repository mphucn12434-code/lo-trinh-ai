import os

import matplotlib.pyplot as plt


def plot_growth(path):
    """Vẽ n và n^2 với n từ 1 đến 50 trên thang log, lưu vào path."""
    ns = list(range(1, 51))
    quadratic = [n * n for n in ns]
    plt.figure()
    plt.plot(ns, ns, label="n")
    plt.plot(ns, quadratic, label="n²")
    plt.yscale("log")
    plt.xlabel("Kích thước đầu vào n")
    plt.ylabel("Số bước (thang log)")
    plt.title("Tuyến tính và bậc hai")
    plt.legend()
    scale = plt.gca().get_yscale()
    lines = len(plt.gca().get_lines())
    plt.savefig(path)
    plt.close()
    return (scale, lines, quadratic[-1])


if __name__ == "__main__":
    scale, lines, last = plot_growth("growth.png")
    assert scale == "log"
    assert lines == 2
    assert last == 2500
    assert os.path.getsize("growth.png") > 0
    print("OK")
