import logging
import os
import time
import warnings
import numpy as np
import onnxruntime as ort
import torch
from onnxruntime.quantization import QuantType, quantize_dynamic
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

warnings.filterwarnings("ignore"); logging.disable(logging.WARNING)
X, y = load_digits(return_X_y=True)
Xtr, Xte, ytr, yte = train_test_split((X / 16).astype("float32"), y, test_size=0.3, random_state=0, stratify=y)


def do(tep):
    opt = ort.SessionOptions(); opt.intra_op_num_threads = 1
    phien = ort.InferenceSession(tep, opt, providers=["CPUExecutionProvider"])
    ten = phien.get_inputs()[0].name
    acc = (phien.run(None, {ten: Xte})[0].argmax(1) == yte).mean()
    t = []
    for i in range(600):
        x = Xte[i % len(Xte)][None]
        t0 = time.perf_counter(); phien.run(None, {ten: x}); t.append((time.perf_counter() - t0) * 1e6)
    return phien.run(None, {ten: Xte})[0], acc, os.path.getsize(tep) / 1024, *np.percentile(t[100:], [50, 95])


if __name__ == "__main__":
    torch.manual_seed(0)
    mang = torch.nn.Sequential(torch.nn.Linear(64, 1024), torch.nn.ReLU(), torch.nn.Linear(1024, 1024), torch.nn.ReLU(), torch.nn.Linear(1024, 10))
    opt = torch.optim.Adam(mang.parameters(), 1e-3)
    for _ in range(8):
        for i in torch.randperm(len(Xtr)).split(64):
            opt.zero_grad(); torch.nn.functional.cross_entropy(mang(torch.tensor(Xtr[i])), torch.tensor(ytr[i])).backward(); opt.step()
    mang.eval()
    torch.onnx.export(mang, (torch.tensor(Xte[:2]),), "f32.onnx", input_names=["x"], output_names=["y"],
                      dynamic_axes={"x": {0: "n"}, "y": {0: "n"}}, dynamo=False)
    quantize_dynamic("f32.onnx", "int8.onnx", weight_type=QuantType.QInt8)

    f, q = do("f32.onnx"), do("int8.onnx")
    with torch.no_grad():
        assert np.allclose(f[0], mang(torch.tensor(Xte)).numpy(), atol=1e-4)
    print("bản ONNX float32 khớp PyTorch")
    print("| bản | độ chính xác | KB | p50 µs | p95 µs |\n|---|---|---|---|---|")
    for ten, k in (("float32", f), ("int8", q)):
        print(f"| {ten} | {k[1]:.3f} | {k[2]:.0f} | {k[3]:.0f} | {k[4]:.0f} |")
    assert q[2] < f[2] / 3.5 and q[1] > f[1] - 0.02
    print("OK")
