import numpy as np

f = lambda p: p[0] ** 2 + 50 * p[1] ** 2
grad = lambda p: np.array([2 * p[0], 100 * p[1]])


class SGD:
    def __init__(self, eta): self.eta = eta
    def step(self, p, g): return p - self.eta * g


class Momentum:
    def __init__(self, eta, gamma=0.9): self.eta, self.gamma, self.v = eta, gamma, 0
    def step(self, p, g):
        self.v = self.gamma * self.v + g; return p - self.eta * self.v


class Adam:
    def __init__(self, eta, b1=0.9, b2=0.999, eps=1e-8): self.eta, self.b1, self.b2, self.eps, self.m, self.v, self.t = eta, b1, b2, eps, 0, 0, 0
    def step(self, p, g):
        self.t += 1
        self.m = self.b1 * self.m + (1 - self.b1) * g; self.v = self.b2 * self.v + (1 - self.b2) * g ** 2
        m_hat = self.m / (1 - self.b1 ** self.t); v_hat = self.v / (1 - self.b2 ** self.t)
        return p - self.eta * m_hat / (np.sqrt(v_hat) + self.eps)


def chay(opt, buoc=300):
    p = np.array([5.0, 5.0])
    for _ in range(buoc):
        p = opt.step(p, grad(p))
    return float(np.linalg.norm(p))


if __name__ == "__main__":
    kq = {"sgd": chay(SGD(0.01)), "momentum": chay(Momentum(0.01)), "adam": chay(Adam(0.1))}
    print({k: round(v, 4) for k, v in kq.items()})
    assert kq["momentum"] < kq["sgd"] and kq["adam"] < kq["sgd"]
    print("OK")
