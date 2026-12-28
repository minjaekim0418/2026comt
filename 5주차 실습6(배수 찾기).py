n = int(input())
k = int(input())
count = 0
for i in range(1, n + 1, 1):
    if i % k == 0:
        count = count + 1
print("1 부터 " + str(n) + "까지의 " + str(k) + "의 배수 갯수는" + str(count) + "개 입니다.")
