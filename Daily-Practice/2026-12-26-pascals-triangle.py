# 2026-12-26 - Pascal's Triangle (Easy)
# Build each row from the previous row: edges are 1, middle values are
# the sum of the two numbers above.

def generate(num_rows):
    triangle = []
    for row in range(num_rows):
        current = [1] * (row + 1)
        for col in range(1, row):
            current[col] = triangle[row - 1][col - 1] + triangle[row - 1][col]
        triangle.append(current)
    return triangle


if __name__ == "__main__":
    assert generate(5) == [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
    assert generate(1) == [[1]]
    print("All tests passed")
