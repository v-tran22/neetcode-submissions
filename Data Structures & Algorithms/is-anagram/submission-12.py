class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        deez = Counter(s)
        nuts = Counter(t)
        return deez == nuts