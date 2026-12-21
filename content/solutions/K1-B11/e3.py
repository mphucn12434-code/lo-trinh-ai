def make_grid(rows, cols, value):
    """Trả về bảng rows x cols chứa value; mỗi hàng là một list riêng."""
    grid = []
    for r in range(rows):
        grid.append([value] * cols)
    return grid


def deep_copy_2d(grid):
    """Trả về bản sao của bảng hai chiều; các hàng cũng được sao chép."""
    result = []
    for row in grid:
        result.append(row[:])
    return result


if __name__ == "__main__":
    bad = [[0] * 3] * 3
    bad[0][0] = 1
    assert bad == [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
    assert bad[0] is bad[1]

    good = make_grid(3, 3, 0)
    good[0][0] = 1
    assert good == [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
    assert good[0] is not good[1]

    shallow = good[:]
    shallow[1][1] = 7
    assert good[1][1] == 7          # bản sao nông vẫn dùng chung hàng

    deep = deep_copy_2d(good)
    deep[2][2] = 9
    assert good[2][2] == 0
    print("OK")
