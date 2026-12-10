class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        # Do not return anything, modify nums1 in-place instead.
        # Setting all pointers to their respective last indices to merge from the end
        i = m - 1 # m-1 means last index of nums1
        j = n - 1
        k = n + m -1
        # Merge Backwards
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i-=1
            else:
                nums1[k] = nums2[j]
                j-=1
            k-=1
        # When only j is remaining
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1
        return nums1
            