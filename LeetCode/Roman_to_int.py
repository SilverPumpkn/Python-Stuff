from multiprocessing.connection import answer_challenge


def romanToInt(s: str) -> int:
    roman_nums = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}

    num = 0
    last = "I"

    for numbers in s[::-1]:
        if roman_nums[numbers] < roman_nums[last]:
            num = num - roman_nums[numbers]
        else:
            num = num + roman_nums[numbers]
        last = numbers
    return num

answer = romanToInt("III")

print(answer)