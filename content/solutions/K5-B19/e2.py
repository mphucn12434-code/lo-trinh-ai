import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score


def ma_tran_nham_lan(y, p, nguong):
    d = p >= nguong
    return {"TP": int(np.sum(d & (y == 1))), "FP": int(np.sum(d & (y == 0))), "FN": int(np.sum(~d & (y == 1))), "TN": int(np.sum(~d & (y == 0)))}


def precision_recall_f1(y, p, nguong):
    m = ma_tran_nham_lan(y, p, nguong)
    pr = m["TP"] / max(m["TP"] + m["FP"], 1); rc = m["TP"] / max(m["TP"] + m["FN"], 1)
    return pr, rc, (2 * pr * rc / (pr + rc) if pr + rc else 0.0)


def roc_auc(y, p):
    nguongs = np.concatenate([[np.inf], np.unique(p)[::-1]])
    P, N = (y == 1).sum(), (y == 0).sum(); fpr, tpr = [], []
    for t in nguongs:
        d = p >= t; tpr.append(np.sum(d & (y == 1)) / P); fpr.append(np.sum(d & (y == 0)) / N)
    fpr, tpr = np.array(fpr), np.array(tpr)
    return fpr, tpr, float(np.sum((fpr[1:] - fpr[:-1]) * (tpr[1:] + tpr[:-1]) / 2))


def prediction_bias(y, p):
    return float(p.mean() - y.mean())


if __name__ == "__main__":
    rng = np.random.default_rng(28)
    y = (rng.random(2000) < 0.3).astype(int); p = np.clip(0.3 * y + 0.3 + 0.25 * rng.normal(size=2000), 0, 1)
    m = ma_tran_nham_lan(y, p, 0.5); cm = confusion_matrix(y, p >= 0.5)
    assert (m["TN"], m["FP"], m["FN"], m["TP"]) == tuple(cm.ravel())
    pr, rc, f1 = precision_recall_f1(y, p, 0.5)
    assert abs(pr - precision_score(y, p >= 0.5)) < 1e-9 and abs(rc - recall_score(y, p >= 0.5)) < 1e-9 and abs(f1 - f1_score(y, p >= 0.5)) < 1e-9
    _, _, auc = roc_auc(y, p)
    assert abs(auc - roc_auc_score(y, p)) < 1e-9, (auc, roc_auc_score(y, p))
    print(f"precision {pr:.3f}, recall {rc:.3f}, F1 {f1:.3f}, AUC {auc:.3f}, bias {prediction_bias(y, p):+.3f}")
    print("OK")
