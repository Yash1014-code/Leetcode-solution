class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}

        for num in arr:
            freq[num] = freq.get(num, 0) + 1

        for num in arr:
            if freq[num] == 1:
                k -= 1

                if k == 0:
                    return num

        return ""
