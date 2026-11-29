class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        k1 = 0
        k2 = len(numbers)-1
        while k1 < k2:
            s = numbers[k1] + numbers[k2]
            if s < target:
                k1 += 1 
            elif s > target:
                k2 -= 1
            else: 
                return [k1 + 1, k2 + 1]