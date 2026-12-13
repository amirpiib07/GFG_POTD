class Solution:
    def evenOdd(self, n: int) -> str:
        # code here
        if n & 1:
            return "You"
        return "Friend"