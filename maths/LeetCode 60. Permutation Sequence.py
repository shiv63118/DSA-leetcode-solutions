class Solution:
    def getPermutation(self, n, k):

        nums = [str(i) for i in range(1, n + 1)]

        k -= 1  # Convert to 0-based indexing

        fact = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i

        result = []

        for i in range(n, 0, -1):

            index = k // fact[i - 1]

            result.append(nums.pop(index))

            k %= fact[i - 1]

        return ''.join(result)