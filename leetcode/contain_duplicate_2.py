class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k <= 0:
            return False

        last_seen = {}  # maps value -> most recent index
        for i, num in enumerate(nums):
            if num in last_seen and i - last_seen[num] <= k:
                return True
            last_seen[num] = i  # insert or update latest index

        return False

#nice brain freezer the discription  is lot confusing