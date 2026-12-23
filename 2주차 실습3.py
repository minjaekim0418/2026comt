a=int(input("첫번째 값 입력:"))
b=int(input("두번째 값 입력:"))
h=int(input("세번째 값 입력:"))

square=a*a
rectangle=a*b
triangle=0.5*a*h
parallel=b*h
trapezoid=(a*b*h*0.5)
recbox=a*b*h
cube=a**3
ring=3.14*((a**2)-(b**2))

print("Square의 한 변의 길이는",a,"이고, 넓이는",square)
print("Rectangle의 가로 길이는",a,"세로 길이는",b,"이고, 넓이는",rectangle)
print("Triangle의 밑변 길이는",a,"높이는",b,"이고, 넓이는",triangle)
print("Parallelogram의 밑변 길이는",a,"세로 길이는",b,"이고, 넓이는",rectangle)
print("Rectangle의 가로 길이는",a,"세로 길이는",b,"이고, 넓이는",rectangle)
print("Rectangle의 가로 길이는",a,"세로 길이는",b,"이고, 넓이는",rectangle)