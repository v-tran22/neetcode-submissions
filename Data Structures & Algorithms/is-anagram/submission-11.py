class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        deez = Counter(t)
        nuts = Counter(s)
        return deez == nuts