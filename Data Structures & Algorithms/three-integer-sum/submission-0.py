class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        triplet=[]
        for i in range(len(nums)):
            if nums[i] == nums[i-1] and i!=0:
                continue
            target = -nums[i]
            left = i+1
            right = len(nums)-1
            while left<right:
                if nums[left] + nums[right] <target:
                    left +=1
                elif nums[left]+nums[right]>target:
                    right -=1
                else:
                    triplet.append([nums[i],nums[left],nums[right]])
                    left+=1
                    while left<right and nums[left] == nums[left-1]:
                        left+=1
        return triplet
            



        