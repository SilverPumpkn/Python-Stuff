def intToRoman(n: str) -> int:

    lookup = {
        "I":1,
        "IV":4,
        "V":5,
        "IX":9,
        "X":10,
        "XL":40,
        "L":50,
        "XC":90,
        "C":100,
        "CD":400,
        "D":500,
        "CM":1000,
        "M":1000}

    output = []
    for k,v in reversed(lookup.items()):
        while n > 0:
            if v <= n:
                output.append(k)
                n = n-v
            else:
                break
    return "".join(output)

answer = intToRoman(3)
print(answer)