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

# at first i tried the dict but i didnt track the last seen index instead i tracted the couts thats why i failed beacause it didnt tract last occurence so i coundnt check the second constraint