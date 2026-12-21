class Solution:
    def advantageCount(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums1.sort()
        n = len(nums1)
        ans = [0] * n

        left = 0
        right = n - 1

        targets = sorted(enumerate(nums2),
                         key=lambda x: x[1], reverse=True)

        for j, current in targets:
            if nums1[right] > current:
                ans[j] = nums1[right]
                right -= 1
            else:
                ans[j] = nums1[left]
                left += 1

        return ans