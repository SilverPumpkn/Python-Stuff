list1 = [1,3,5,7]
list2 = [4,2,6,8]
list1.sort()
list2.sort()
j=0 
i=0
res = []

while i < len(list1) and j < len(list2):
    if list1[i] < list2[j]:
        res.append(list1[i])
        i = i + 1
    else:
        res.append(list2[j])
        j = j + 1
res = res + list1[i:] + list1[j:]

print (str(res))

# res = sorted(list1 + list2)
# print(res)
