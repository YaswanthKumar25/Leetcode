class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hash={}
        for i in s:
            if i in hash:
                hash[i]+=1
            else:
                hash[i]=1
        req=len(hash)-k
        cnt=0
        for i in range(req):
            mini=min(hash.values())
            cnt+=mini
            key=next(k for k,v in hash.items() if v == mini)
            del hash[key]
        return cnt
        
        