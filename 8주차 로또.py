import random
lotto=[]

i=0
while len(lotto)<6:
    num = random.randint(1,45)
    check=True
    for x in lotto:
        if x == num:
            check = False
    if check == True:
        lotto.append(num)
    i=i+1


print(lotto)