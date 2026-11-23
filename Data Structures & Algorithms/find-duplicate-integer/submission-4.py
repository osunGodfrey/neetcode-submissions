class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        tag = set()
        for n in nums:
            if n in tag:
                return n
            tag.add(n)
        