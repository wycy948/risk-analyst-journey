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
year = int(input('请输入年份：'))
if (year % 100 != 0 and year % 4 == 0) or (year % 100 == 0 and year % 400 == 0):
    print(f'{year}是闰年')
else:
    print(f'{year}是平年')

