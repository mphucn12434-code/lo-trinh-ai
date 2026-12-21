import pandas as pd

if __name__ == "__main__":
    tien_do = pd.DataFrame({
        "module": ["K1", "K1", "K2", "K2", "K3"],
        "bai": [1, 2, 1, 2, 1],
        "gio": [4.0, 4.0, 3.0, 3.0, 4.0],
        "xong": [True, True, True, False, False],
    })
    assert tien_do.shape == (5, 4)
    tien_do.to_csv("tien-do.csv", index=False)
    doc_lai = pd.read_csv("tien-do.csv")
    print(doc_lai.dtypes)
    assert doc_lai.shape == (5, 4)
    assert doc_lai["gio"].dtype == "float64" and doc_lai["xong"].dtype == "bool"
    assert doc_lai["module"].tolist() == tien_do["module"].tolist()
    assert doc_lai[["bai", "gio", "xong"]].equals(tien_do[["bai", "gio", "xong"]])

    tien_do.to_csv("co-index.csv")                       # quên index=False
    assert pd.read_csv("co-index.csv").columns[0] == "Unnamed: 0"
    print("OK")
