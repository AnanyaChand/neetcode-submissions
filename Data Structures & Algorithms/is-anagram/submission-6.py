class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d=dict()
        f=dict()
        for i in range(len(s)):
            if s[i] not in d:
                count=1
                d[s[i]]=count
            else:
                d[s[i]]+=1

        for i in range(len(t)):
            if t[i] not in f:
                count=1
                f[t[i]]=count
            else:
                f[t[i]]+=1
        
        if d==f:
            return True
        else:
            return False
        