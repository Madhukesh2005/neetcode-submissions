class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        presum=[0]*len(nums)
        presum[0]=nums[0]
        for i in range(1,len(nums)):
            presum[i]=presum[i-1]+nums[i]
        map={0:1}
        count=0
        sum=0
        for i in range (len(presum)):
            sum+=nums[i]
            if sum-k in map:
                count+=map[sum-k]
            map[sum]=map.get(sum,0)+1
        return count

        




        