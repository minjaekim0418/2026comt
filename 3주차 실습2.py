num=input("2진수 입력:")
num=float(num)*100



part10000 = (num//10000)*4
part1000 = ((num//1000)%10)*2
part100 = (((num//100))%10)*1
part10 = ((num//10)%10)*0.5
part1 = (num%10)*0.25



print("2진수 변환:",part10000+part1000+part100+part10+part1)
