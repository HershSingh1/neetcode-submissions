from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sdict = defaultdict(int)
        tdict = defaultdict(int)
        for letter in s:
            sdict[letter] += 1
        for letter in t: 
            tdict[letter] += 1
        if sdict==tdict:
            return True
        return False