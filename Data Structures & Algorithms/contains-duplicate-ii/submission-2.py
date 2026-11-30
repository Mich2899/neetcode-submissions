#[1,2,3,4,5,1]
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        
        store = {}

        for i in range(0,len(nums)):
            if nums[i] in store:
                diff = abs(store[nums[i]] - i)
                if(diff<=k):
                    return True
                else:
                    store[nums[i]] = i
            else:
                store[nums[i]] = i

        return False
