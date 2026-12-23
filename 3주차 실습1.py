
num=input("2진수 입력:")
num=int(num)

part100 = (num//100)*4
part10 = ((num//10)%10)*2
part1 = (num%10)*1
print("2진수 변환:",part100+part10+part1)


