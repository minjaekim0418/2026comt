import random
age = int(input("나이를 입력하세요: "))

# 16세 이상 : 바로 대여 가능 + 보너스 이벤트 참여
if age >= 16:
    print("야간 대여가 가능합니다.")
    coin = random.choice([0, 1])   # 0 = 앞면, 1 = 뒷면
    if coin == 0:
        print("앞면! 당첨. 대여료는 무료입니다.")
    else:
        print("뒷면! 꽝. 대여료는 1000원입니다.")

#10~15세 : 보호자가 있을 때만 가능, 이벤트는 참여 못 함
elif age >= 10:
    guardian = input("보호자와 함께 왔나요? (예/아니오): ")
    if guardian == "예":
        print("야간 대여가 가능합니다. 대여료는 1000원입니다.")
    else:
        print("보호자가 없어서 대여할 수 없습니다.")

#9세 이하 : 보호자가 있어도 불가능
else:
    print("9세 이하는 대여할 수 없습니다.")