class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        p = list(s)
        q = list(t)
        
        p.sort()
        q.sort()

        if len(p) == len(q):
            for i,j in zip(p,q):
                if i != j:
                    return False
        
        else:
            return False

        return True
