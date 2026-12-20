# 循环嵌套：输出一个长度m，宽度为n的长方形
"""
    * * * * * *
    * * * * * *
    * * * * * *
"""
# m = int(input('请输入长方形的长：'))
# n = int(input('请输入长方形的宽：'))
# for j in range(n):
#     for i in range(m):
#         print('*',end = '  ')
#     print(' ')

# 案例：输出9x9乘法表
for j in range(1,10):
    for i in range(1,j+1):
        print(f'{i} x {j} = {i*j}',end = '\t')
    print()
