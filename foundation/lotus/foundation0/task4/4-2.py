tree_h = list(map(int,input().split()))
tao_h = int(input())
cnt =0
for i in tree_h:
    if tao_h+30>=i:
        cnt+=1
print(cnt)
        