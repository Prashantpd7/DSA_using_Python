# Flood Fill (LeetCode 733, Easy)
# Date: 2026-12-08
# Recolour a connected region of equal pixels starting from (sr, sc).

from collections import deque


def flood_fill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    """Return the image after flood-filling from (sr, sc) with color."""
    start = image[sr][sc]
    if start == color:
        return image
    rows, cols = len(image), len(image[0])
    queue = deque([(sr, sc)])
    image[sr][sc] = color
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == start:
                image[nr][nc] = color
                queue.append((nr, nc))
    return image


if __name__ == "__main__":
    print(flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2))
    # [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
