class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        for i, n in enumerate(nums): #Index, Element
            difference = target - n
            #Remainder of Target minus Num at current Index
            if difference in dict:
                return [dict[difference], i]
                #If the difference/element exists, return the index paired
                #with the difference + current Index
            dict[n] = i
            #Place index as value with number as key
