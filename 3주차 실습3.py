n= int(input("n*n*n에서 n의 값 입력: "))
total = n**3
all_face = total*6
total_face = (n*n)*6
hide_face=all_face-total_face

print(str(n)+"*"+str(n)+"*"+str(n),"로 구성된 큐브의 전체 개수는",str(total)+"개 입니다")
print(str(n)+"*"+str(n)+"*"+str(n),"로 구성된 큐브의 전체 조각의 면수는",str(all_face)+"개 입니다")
print(str(n)+"*"+str(n)+"*"+str(n),"로 구성된 큐브의 숨겨진 조각의 면수는",str(hide_face)+"개 입니다.")
print(str(n)+"*"+str(n)+"*"+str(n),"로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수는",str(total_face)+"개 입니다.")
