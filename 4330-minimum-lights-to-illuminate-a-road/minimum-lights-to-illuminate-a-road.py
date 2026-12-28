class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Sweep-line / difference array for existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # 2. Greedy scan over dark positions
        ans = 0
        cov = 0
        i = 0
        while i < n:
            cov += diff[i]
            if cov > 0:
                i += 1
            else:
                # Place one additional bulb to cover i, i+1, i+2
                ans += 1
                # Advance cov through i+1 and i+2 before jumping to i+3
                for k in range(1, 3):
                    if i + k < n:
                        cov += diff[i + k]
                i += 3

        return ans