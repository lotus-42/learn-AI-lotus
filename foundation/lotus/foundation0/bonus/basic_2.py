for i in range(1,10):
    for j in range(1,i+1):
        if j != i:
            print(f'{j}*{i}={i*j}',end =" ")
        else:
            print(f'{j}*{i}={i*j}')

