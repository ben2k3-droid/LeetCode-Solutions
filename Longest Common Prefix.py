"""
Longest Common Prefix

Write a function to find the longest common prefix string amongst an array of strings.
If there is no common prefix, return an empty string "".

Example 1:
Input: strs = ["flower","flow","flight"]
Output: "fl"
"""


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
