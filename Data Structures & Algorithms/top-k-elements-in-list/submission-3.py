class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        sD = sorted(d.items(),reverse=True,key=lambda x: x[1])
        ans = []
        for i in range(k):
            ans.append(sD[i][0])
        return ans


