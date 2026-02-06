import random  # 导入随机数库，用于生成神秘数字

# 游戏欢迎界面
print("="*40)
print("      Python猜数字小游戏 V1.0")
print("      规则：猜1~100的整数，猜中即胜")
print("      提示：电脑会告诉你猜大了/小了")
print("="*40)

# 核心游戏逻辑
secret_num = random.randint(1, 100)  # 随机生成1-100的神秘数字
guess_count = 0  # 统计猜的次数

while True:
    # 获取玩家输入，并做防错处理（避免输入非数字）
    try:
        player_guess = int(input("\n请输入你猜的数字（1-100）："))
        guess_count += 1  # 每输入一次，次数+1

        # 判断输入范围
        if player_guess < 1 or player_guess > 100:
            print("⚠️  请输入1~100之间的数字，别耍赖！")
            guess_count -= 1  # 无效输入，次数不统计
            continue

        # 判断猜的结果
        if player_guess > secret_num:
            print("❌ 猜大了！再小一点～")
        elif player_guess < secret_num:
            print("❌ 猜小了！再大一点～")
        else:
            # 猜对了，结束游戏
            print("\n🎉 恭喜你！猜对啦！")
            print(f"🎊 神秘数字就是：{secret_num}")
            print(f"📝 你一共猜了 {guess_count} 次")
            # 按次数评段位，增加趣味
            if guess_count <= 5:
                print("🏆 段位：猜数大神！太厉害了！")
            elif guess_count <= 10:
                print("🥈 段位：猜数高手！继续加油！")
            else:
                print("🥉 段位：猜数萌新！多玩几次就熟练啦～")
            break  # 退出循环，游戏结束

    # 处理玩家输入非数字的情况
    except ValueError:
        print("⚠️  请输入纯数字！别输字母/符号～")

# 游戏结束
print("\n👋 游戏结束，下次再来玩！")