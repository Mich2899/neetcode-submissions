#[1,2,3,4,5,1]
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        window = set()
        L = 0

        for R in range(0,len(nums)):
            if (R-L)>k:
                window.remove(nums[L])
                L+=1

            if nums[R] in window:
                return True
            else:
                window.add(nums[R])

        return False