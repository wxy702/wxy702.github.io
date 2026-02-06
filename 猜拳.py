import random  # 导入随机库，让电脑随机出拳

# 游戏初始化
player_score = 0  # 玩家分数
computer_score = 0  # 电脑分数
# 定义可选出拳，数字对应文字，方便玩家输入
choices = {1: "石头", 2: "剪刀", 3: "布"}
print("="*50)
print("      Python 石头剪刀布 V1.0 | 与电脑对战（三局两胜）")
print("      出拳规则：输入 1=石头  2=剪刀  3=布  0=退出游戏")
print("      计分规则：赢一局得1分，先得2分者获胜！")
print("="*50)

# 核心游戏循环
while True:
    # 打印当前比分
    print(f"\n【当前比分】玩家：{player_score}  VS  电脑：{computer_score}")
    
    # 玩家出拳（防错处理：非数字/超出范围都提示）
    try:
        player_choice = int(input("请输入你的出拳（1/2/3，0退出）："))
        # 退出游戏
        if player_choice == 0:
            print("\n👋 你选择退出游戏，下次再来对战！")
            break
        # 出拳合法判断
        elif player_choice not in [1,2,3]:
            print("⚠️  只能输入0/1/2/3，别输其他数字哦！")
            continue
    # 处理输入非数字的情况（字母/符号）
    except ValueError:
        print("⚠️  请输入纯数字！别输字母、符号或空格～")
        continue
    
    # 电脑随机出拳（1/2/3）
    computer_choice = random.randint(1,3)
    print(f"💻 电脑出拳：{choices[computer_choice]}")
    print(f"🙋 你的出拳：{choices[player_choice]}")

    # 胜负判断逻辑
    if player_choice == computer_choice:
        print("🤝 本局平局！双方都没得分～")
    # 玩家赢的情况：石头赢剪刀、剪刀赢布、布赢石头
    elif (player_choice ==1 and computer_choice ==2) or \
         (player_choice ==2 and computer_choice ==3) or \
         (player_choice ==3 and computer_choice ==1):
        print("🎉 本局你赢啦！得1分～")
        player_score +=1
    # 电脑赢的情况
    else:
        print("💔 本局电脑赢了！电脑得1分～")
        computer_score +=1

    # 三局两胜判定：先得2分者获胜，结束游戏
    if player_score == 2:
        print("\n🏆 恭喜你！总比分获胜，你是石头剪刀布大神！")
        print(f"【最终比分】玩家：{player_score}  VS  电脑：{computer_score}")
        break
    elif computer_score == 2:
        print("\n💻 电脑获得最终胜利！下次加油打败它～")
        print(f"【最终比分】玩家：{player_score}  VS  电脑：{computer_score}")
        break

# 游戏结束
print("\n🎮 游戏结束，感谢游玩！")