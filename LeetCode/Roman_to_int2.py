def romanToInt(s: str) -> int:
    roman_nums = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
    ans = 0

    for i in range(len(s)):
        if i+1 < len(s) and roman_nums[s[i]] < roman_nums[s[i+1]]:
            ans = ans - roman_nums[s[i]]
        else:
            ans = ans + roman_nums[s[i]]
    return ans

answer = romanToInt("III")
print(answer)

