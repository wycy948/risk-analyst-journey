# # while循环：输出“人生苦短，我用python”10遍
#
# i=0
# while i<10:
#     print('人生苦短，我用python')
#     i=i+1
# else:                              #可有可无，看情况
#     print('输出完毕，循环结束')

# 案例：计算1-100的偶数和
total = 0
i = 1
while i <= 100:
    if i % 2 == 0:
        total = total + i
    i = i + 1
else:
    print(f'1-100的偶数和等于{total}')