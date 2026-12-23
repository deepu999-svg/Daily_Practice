def removeElement(nums: list[int], val: int) -> int:
        
        l=len(nums)-1
        for i in range(l,-1,-1):
            if nums[i]==val:
                nums.pop(i)
        return nums
k=[1,2,3,4,5,6,5,4,3,3,2,1]
print(removeElement(k,3))
