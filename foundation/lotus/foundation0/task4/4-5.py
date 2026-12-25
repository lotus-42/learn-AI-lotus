n = int(input())
names = [""]*(n+1)#需要一个字符占位，不然还是空列表
for i in range(1,n+1):
    name = input()
    names[i] =name
    
m = int(input())
for i in range(m):
    s = input().split()
    u = int(s[0])
    v = int(s[1]) #记得加上int
    names[u] = "I_love_"+names[v]
print(names[1])