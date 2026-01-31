def isPalindrome(x):
    if x < 0:
        return False

    number = x

    reverse = 0

    while number:
        reverse = reverse * 10 + number % 10
        number = number // 10 
    return x == reverse

answer = isPalindrome(123)
print(answer)
    

# def isPalindrome(s):
#     x=list(s)
#     y=[]
#     y.extend(x)
#     x.reverse()
#     if(x==y):
#         return True
#     return False
 
# # Driver Code
# s = "10"
# ans = isPalindrome(s)
 
# if ans:
#     print("Yes")
 
# else:
#     print("No")