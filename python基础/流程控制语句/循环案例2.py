"""
    猜数字游戏
    1 import random
    2 random_number = random.randint(a:1, b:100)

    系统随机生成一个随机数
    用户根据提示猜数字，并将所猜的数字输入系统
    如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
    如果猜对，系统自动退出，游戏结束
"""
import random
random_num = random.randint(1,100)

while True:
    num = int(input('请输入一个数：'))
    if num > random_num:
        print('这个数猜大了')
    elif num < random_num:
        print('这个数猜小了')
    else:
        print('猜中了，恭喜你')
        break
print(f'这个数是:{random_num}')