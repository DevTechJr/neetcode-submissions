class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits = [str(digit) for digit in digits]
        num = str( int(''.join(digits)) + 1 )
        
        
        return [int(digit) for digit in num]