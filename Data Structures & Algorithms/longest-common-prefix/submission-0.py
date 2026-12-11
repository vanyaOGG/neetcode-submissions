class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
            
        min_length = min(len(s) for s in strs)

        for i in range(min_length):
            char = strs[0][i]
            for j in range(1, len(strs)):
                if strs[j][i] != char:
                    return strs[0][:i]

        return strs[0][:min_length]