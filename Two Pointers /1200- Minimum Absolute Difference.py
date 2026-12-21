class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr.sort()

        mini = float("inf")

        for i in range(1, len(arr)):
            diff = arr[i] - arr[i-1]
            mini = min(mini, diff)

        ans = []

        for i in range(1, len(arr)):
            diff = arr[i] - arr[i-1]

            if diff == mini:
                ans.append([arr[i-1], arr[i]])

        return ans
