# 将用户输入的10个数，存储到一个列表中，结果输出一个最大值，一个最小值和一个平均值
# 定义列表
num_list = []
# 用户输入数字
for i in range(10):
    num = int(input('请输入一个正确的数字：'))
    num_list.append(num)
num_list.sort()
print(num_list)
print('最大值是：',num_list[9])
print('最小值是：',num_list[0])
print('平均值是：',sum(num_list)/len(num_list))