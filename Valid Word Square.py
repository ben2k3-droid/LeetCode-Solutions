"""
422. Valid Word Square

Given an array of strings words, return true if it forms a valid word square.
A sequence of strings forms a valid word square if the kth row and column read the same string, 
where 0 <= k < max(numRows, numColumns).

Constraints:
- 1 <= words.length <= 500
- 1 <= words[i].length <= 500
- words[i] consists of only lowercase English letters.
"""

class Solution:
    def validWordSquare(self, words: List[str]) -> bool:
        for r in range(len(words)):
            for c in range(len(words[r])):
                if c>=len(words)or r>=len(words[c]): #check boundaries of rows and columns, return false if unmatched
                    return False
                c1=(words[r])[c]
                c2=(words[c])[r]
                if c1!=c2:
                    return False
                
        return True
        
