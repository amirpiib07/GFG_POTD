class Solution:
    def isVowel(self, ch: str) -> bool:
        # code here
        if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
            return True
        return False