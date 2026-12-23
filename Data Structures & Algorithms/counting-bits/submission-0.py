class Solution:
    def countBits(self, n: int) -> List[int]:
        ones_list = []
        for i in range(n+1):
            ones = 0
            for j in range(32):
                if (1 << j) & i:
                    ones += 1
            ones_list.append(ones)
        return ones_list