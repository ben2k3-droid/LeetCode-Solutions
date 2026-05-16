class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
       
        res=""
        word=strs[0]
        for i in range(len(word)):
            ch=word[i]
            j=1
            while j<len(strs) and i <len(strs[j]):
                if ch==(strs[j])[i]:
                    j+=1
                else:
                    return res
            if j<len(strs):
                return res
            res+=ch
        return res
