# # for循环：遍历输入的字符串
# msg = input('请输入要遍历的字符串：')
# for s in msg:
#     print(f'元素：{s}')
# else:
#     print('遍历结束')



# 案例：计算1-100的奇数和
# total = 0
# for i in range(1,101):
#     if i % 2 == 1:
#         total = total + i
# print(f'1-100的奇数和为：{total}')

# total = 0
# for i in range(1,101,2):
#     total = total + i
# print(f'1-100的奇数和为：{total}')

# 案例：计算100-500中3的倍数的数字和
total = 0
for i in range(100,501):
    if i % 3 == 0:
        total = total + i
print(f'100-500中3的倍数的数字和为：{total}')