def longestCommonPrefix(strs: list[str]) -> str:
    ans = ""
    for i in range(len(strs[0])):
        for s in strs:
            if i == len(s) or s[i] != strs[0][i]:
                return ans
        ans = ans + strs[0][i]
    return ans
input = ["flower","flow","flight"]
answer = longestCommonPrefix(input)
print(answer)
