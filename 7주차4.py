num = int(input())
for i in range(2,10):
    if i != num:
        for j in range(1,10):
            print(f"{i} X {j} = {i*j}")
        