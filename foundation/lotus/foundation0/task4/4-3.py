def check(y):
    if (y%4==0 and y%100!=0) or (y%100==0 and y%400==0):
        return True
    return False

s = input().split()
x =  int(s[0])
y = int(s[1])
a = []
cnt =0
for i in range(x,y+1):
    if check(i):
        cnt+=1
        a.append(i)

print(cnt)
for i in a:
    print(f"{i} ",end="")