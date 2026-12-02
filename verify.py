"""Check the 84 by 84 configuration with Python 3 and integer arithmetic."""

from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parent
ALPHABET = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz#$%&@?!()[]<>{}=*+|-/~^_:;,.'
REMOVED = {(3, 53), (31, 62), (53, 76), (62, 48)}
ADDED = {(0, 1), (0, 62), (1, 79), (31, 81), (62, 79),
         (78, 0), (81, 48), (81, 83), (83, 81)}


def check_points():
    points = []
    for line in (ROOT / 'points.txt').read_text(encoding='ascii').splitlines():
        x, y = map(int, line.split())
        if not (0 <= x < 84 and 0 <= y < 84):
            raise ValueError(f'Point outside the grid: {(x, y)}')
        points.append((x, y))
    if len(points) != 157 or len(set(points)) != 157:
        raise ValueError('Expected exactly 157 distinct points')

    count = 0
    for (x, y), (a, b), (c, d) in combinations(points, 3):
        if (a - x) * (d - y) == (b - y) * (c - x):
            raise ValueError(f'Collinear triple: {(x, y), (a, b), (c, d)}')
        count += 1
    print(f'Verified 157 distinct points in the grid and {count:,} noncollinear triples.')
    return set(points)


def reconstruct():
    code = (ROOT / 'seed76.txt').read_text(encoding='ascii').strip()
    if len(code) != 153 or code[0] != 'o':
        raise ValueError('Unexpected order-76 seed encoding')
    seed = {(ALPHABET.index(char), i // 2) for i, char in enumerate(code[1:])}
    if len(seed) != 152 or any(x >= 76 for x, y in seed):
        raise ValueError('Invalid order-76 seed')
    shifted = {(x + 2, y + 2) for x, y in seed}
    if not REMOVED <= shifted or ADDED & shifted:
        raise ValueError('Edits do not apply to this seed')
    return (shifted - REMOVED) | ADDED


if __name__ == '__main__':
    if check_points() != reconstruct():
        raise ValueError('Reconstructed set differs from the coordinate file')
    print('Reconstruction from the published 76 by 76 configuration agrees exactly.')
