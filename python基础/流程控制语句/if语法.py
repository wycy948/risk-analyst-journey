# # if判断如果分数大于680就上北大
# score = 700
# if score >= 680:
#     print('欢迎来北大')
#     print('祝贺你')
# print('-----------')





# # if案例 -->完成b站登入功能的实现
# # 正确的登入账号和密码
# ok_account = '88888888'
# ok_password = '666666'
#
# # 1.输入账号和密码
# account = input('账号:')
# password = input('密码:')
#
# # 2.判断账号密码是否正确
# if account == ok_account and password == ok_password:
#     print('账号和密码正确')
#     print('登入成功')
#
# # 3.判断是否错误
# if account != ok_account or password != ok_password:
#     print('账号或密码错误')
#     print('登入失败')




# if...else判断
# 案例：给出一个年份，判断闰年还是平年，如果是非整百年份，且整除4等于0就是闰年，如果是整百年份，且整除400等于0就是闰年
# year = int(input('请输入年份：'))
# if (year % 100 != 0 and year % 4 == 0) or (year % 100 == 0 and year % 400 == 0):
#     print(f'{year}是闰年')
# else:
#     print(f'{year}是平年')


# if...elif...else
#案例：根据用户输入的数字，判断是大于0，小于0，还是等于0
# number = int(input('请输入数字：'))
# if number > 0:
#     print(f'{number}大于0')
# elif number < 0:
#     print(f'{number}小于0')
# else:
#     print(f'{number}等于0')

#案例：根据用户输入的用户名和密码登入系统
# username = input('请输入用户名：')
# password = input('请输入密码：')
# if username == 'jiangxi' and password == '666':
#     print('登录成功')
# elif username == 'hangzhou' and password == '888':
#     print('登录成功')
# elif username == 'shanghai' and password == '999':
#     print('登录成功')
# else:
#     print('用户名或密码错误，登录失败')




#案例：根据输入的三个边的边长，判断三角形是等腰还是等边或者普通三角形
     #三角形的判定：任意两边之和大于第三边
a = float(input('请输入第一个边长：'))
b = float(input('请输入第二个边长：'))
c = float(input('请输入第三个边长：'))
if a + b > c and a + c > b and b + c > a:
    if a == b and b == c:
        print(f'{a}、{b}、{c}：构成一个等边三角形')
    elif a == b or b == c or a == c:
        print(f'{a}、{b}、{c}：构成一个等腰三角形')
    elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
        print(f'{a}、{b}、{c}：构成一个直角三角形')
    else:
        print(f'{a}、{b}、{c}：这是一个普通三角形')
else:
    print('这三边构不成三角形')