# # match...case -->工作日程匹配
# day = input('请输入星期几（1-7）：')
# match day :
#     case '1':
#         print('星期一：工作会议日')
#     case '2':
#         print('星期二：学习培训日')
#     case '3':
#         print('星期三：项目开发日')
#     case '4':
#         print('星期四：代码审查日')
#     case '5':
#         print('星期五：总结规划日')
#     case '6' |'7':
#         print('周末休息')
#     case _:
#         print('输入有误')



# 案例：基于match...case...设计一个简易计算器，可以实现+、-、*、/的功能，用户输入两个数字和计算符就可以得出结果

num1 = float(input('请输入第一个数：'))
num2 = float(input('请输入第二个数：'))
oper = input('请输入计算符（+、-、*、/）：')
match oper :
    case '+':
        print(f'{num1} + {num2} = {num1 + num2}')
    case '-':
        print(f'{num1} - {num2} = {num1 - num2}')
    case '*':
        print(f'{num1} * {num2} = {num1 * num2}')
    case '/' if num2 != 0:
        print('{num1} / {num2} = {num1 / num2}')
    case _:
        print('输入错误')
