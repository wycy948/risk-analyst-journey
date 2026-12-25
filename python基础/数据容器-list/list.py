s = [1,2,3,4,5,6,7,8,9]
print(s)
print(s[1])
print(s[2])
print(s[-5])
print(s[-1])

s[0] = 0
print(s)
s[8] = 0
print(s)

del s[0]
print(s)

for num in s:
    print(num)