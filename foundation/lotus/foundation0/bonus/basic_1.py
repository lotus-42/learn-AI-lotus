def way1(x:int , y:int, z:int ) -> None: #硬比大小
    if x>=y and x>=z:
        n1 = x
    if y>=x and y>=z:
        n1 = y
    if z>=x and z>=y:
        n1 = z
    if x<=y and x<=z:
        n3 = x
    if y<=x and y<=z:
        n3 = y
    if z<=x and z<=y:
        n3 = z
    n2 = x+y+z-n1-n3
    print(f"{n1}>{n2}>{n3}")

def way2(x:int , y:int, z:int ) -> None: #青春版冒泡(?
    for i in range(2):
        if x<y:
            x,y = y,x
        if y<z:
            y,z = z,y
    print(f"{x}>{y}>{z}")

def way3(x:int , y:int, z:int ) -> None: #max，min函数
    n1 = max(x,y,z)
    n3 = min(x,y,z)
    n2 = x+y+z-n1-n3
     
    print(f"{n1}>{n2}>{n3}")

def way4(x:int , y:int , z:int)-> None: #排序
    arr = [x,y,z]
    arr.sort(reverse = True)
    print(f"{arr[0]}>{arr[1]}>{arr[2]}")
    
