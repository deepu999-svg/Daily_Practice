class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        li=[]
        l=len(nums)
        nums.sort()
        

        for i in range(l-3):
            if i > 0 and nums[i]== nums[i-1]:
                continue


            for j in range(i+1,l-2):
                if j > i+1 and nums[j]== nums[j-1]:
                    continue

                left = j+1
                right=l-1

                while left < right:
                    curr=nums[i]+nums[j]+nums[left]+nums[right]

                        
                    if curr > target:
                        right-=1
                        continue
                    elif curr < target:
                        left+=1
                        continue
                    else:
                        li.append([nums[i],nums[j],nums[left],nums[right]])
                        left+=1
                        right-=1
                    while nums[right]==nums[right+1]:
                            right -=1
                            if left >right :
                                break
                    while nums[left]==nums[left-1]:
                            left +=1
                            if left >right :
                                break
        return li
            
        # much awaited 4 sum not the best version but the best worst case time complexity 