from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        yo = defaultdict(int)
        answer = [0, 0]
        for i in range(len(nums)):
            if target-nums[i] in yo:
                answer[0] = yo[target-nums[i]]
                answer[1] = i
                return(answer)
            yo[nums[i]] = i
    



            