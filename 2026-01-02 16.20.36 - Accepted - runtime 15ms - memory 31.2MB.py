class Solution:
    def getXORSum(self, arr1: List[int], arr2: List[int]) -> int:
        # Key insight: XOR of (a AND b) for all pairs equals (XOR of arr1) AND (XOR of arr2)
        # This is because XOR distributes over AND in a specific way
        
        from functools import reduce
        from operator import xor
        
        xor1 = reduce(xor, arr1, 0)
        xor2 = reduce(xor, arr2, 0)
        
        return xor1 & xor2