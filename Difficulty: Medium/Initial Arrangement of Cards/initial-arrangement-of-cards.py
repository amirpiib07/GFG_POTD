class Solution:
    def rotation(self, n: int) -> list[int]:
            positions = list(range(n))
            arrangement = [0] * n
            pos_i = 0
            for i in range(1, n + 1):
                pos_i = (pos_i + i) % len(positions)
                arrangement[positions[pos_i]] = i
                del positions[pos_i]
            return arrangement
