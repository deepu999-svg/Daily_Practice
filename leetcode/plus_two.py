class Solution:
    def plusOne(self, nums: list[int]) -> list[int]:
        carry=0
        for i in range(len(nums)-1,-1,-1):
            
            if i==len(nums)-1:
                if nums[i]==9:
                    carry=1
                    nums[i]==0
                else: 
                    nums[i]+=1
                
            if carry==1:
                if nums[i]==9:
                    nums[i]=0
                    carry=1
                
                else :
                    nums[i]+=1
                    carry=0
                
        if carry==1:
            nums.insert(0,1)
        return nums

        