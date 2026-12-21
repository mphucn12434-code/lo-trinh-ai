import os

import matplotlib.pyplot as plt


def letter_frequency(text):
    freq = {}
    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch, 0) + 1
    return freq


def plot_summary(path, text, scores):
    """Vẽ biểu đồ cột tần suất chữ cái và histogram điểm vào một hình hai ô."""
    freq = letter_frequency(text)
    letters = sorted(freq)
    counts = [freq[ch] for ch in letters]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].bar(letters, counts)
    axes[0].set_title("Tần suất chữ cái")
    heights, edges, patches = axes[1].hist(scores, bins=5, range=(0, 10))
    axes[1].set_title("Phân bố điểm")
    axes[1].set_xlabel("Điểm")
    axes[1].set_ylabel("Số bài")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
    return (letters, counts, list(heights))


if __name__ == "__main__":
    scores = [3.5, 4, 5, 5.5, 6, 6, 6.5, 7, 7, 7, 7.5, 8, 8, 8, 8.5, 9, 9, 9.5, 10, 2]
    letters, counts, heights = plot_summary("summary.png", "machine learning", scores)
    assert counts[letters.index("n")] == 3
    assert sum(counts) == 15
    assert len(heights) == 5 and sum(heights) == 20
    assert os.path.getsize("summary.png") > 0
    print("OK")
