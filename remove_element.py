def removeElement(nums: list[int], val: int) -> int:
        
        for i in range(len(nums)-1,-1,-1):
            if nums[i]==val:
                nums.pop(i)
        return nums
k=[1,2,3,4,5,6,5,4,3,3,2,1]
print(removeElement(k,3))
#we can do it even form front but we need to ofset the indices every time we pop so i came from back and this has the best runtime and storage
#its hard to slove medium problems for now im only caplble of solving easy that to with few wrong tries 
#buts that's progress i belive 
print("no more day files form today there will be leetcode folder")