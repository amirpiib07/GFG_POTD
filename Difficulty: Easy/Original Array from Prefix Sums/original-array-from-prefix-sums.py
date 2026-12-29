class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        # code here
        arr = [presum[0]] * len(presum)
        for j in range(1, len(presum)):
            arr[j] = presum[j] - presum[j - 1]
        return arr