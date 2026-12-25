s = [20,54,86,99,45,68,75,12,46,74,26]
print(s)
# append():在列表尾部追加元素
s.append(100)
print(s)

# insert():在指定索引之前插入元素
s.insert(5,28)
print(s)

# remove():移除列表中第一个匹配到的元素
s.remove(12)
print(s)

# pop():删除列表中指定索引位置的元素并返回(如果未指定，默认删除最后一个)
e = s.pop(2)
print(e)
print(s)

e = s.pop()
print(e)
print(s)

# sort():排序
s.sort()
print(s)

# reverse():反转列表元素
s.reverse()
print(s)