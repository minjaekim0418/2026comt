import random

hit = 0        # 안타 개수
homerun = 0    # 홈런 개수

#500원을 넣어 시작
money = int(input("시작하려면 500원을 투입하세요: "))
while money != 500:
    money = int(input("500원을 투입해야 합니다: "))

#투구 5회로 설정
for i in range(1, 6):
    print(i, "회")
    swing = int(input("스윙 위치(1~9)를 입력하세요: "))

    #1~9가 아니면 다시 받기
    while swing < 1 or swing > 9:
        swing = int(input("1~9만 가능합니다. 다시 입력하세요: "))

    #던진 위치 출력
    ball = random.randint(1, 9)
    print("투구 위치는", ball, "이다, 스윙 위치는", swing, "이다.")

    #던진 위치와 랜덤 위치가 같으면 홈런, 차이가 1아면 안타, 나머지는 헛스윙
    if ball == swing:
        print("홈런이다.")
        homerun = homerun + 1
    elif ball == swing + 1 or ball == swing - 1:
        print("안타이다.")
        hit = hit + 1
    else:
        print("헛스윙이다.")

#5회 종료 후 결과 보여주기
print("게임 종료. 안타 개수는", hit, "개이다, 홈런 개수는", homerun, "개이다.")