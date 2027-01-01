class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        map={}
        n=len(nums)//3
        print(n)
        for num in nums:
            if num in map:
                map[num]+=1
            else:
                map[num]=1
        arr=[]
        for k,v in map.items():
            if v>n:
                arr.append(k)
        return arr
