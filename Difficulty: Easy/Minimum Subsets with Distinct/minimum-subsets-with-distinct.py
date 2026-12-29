class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        m={}
        for i in arr:
            if i not in m:
                m[i]=1
            else:
                m[i]=m[i]+1
        s=0        
        for k,v in m.items():
            if s<v:
                s=v
        return s