class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        k1 = len(digits) - 1
        while k1 >= 0 and digits[k1] - 9 >= 0:
            digits[k1] = 0
            k1 -= 1
        if k1 == -1:
            digits.insert(0,1)
        else:
            digits[k1] += 1
        return digits