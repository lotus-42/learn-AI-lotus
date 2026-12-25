def solve(a:list)->dict:
    cnt = {}
    for i in a:
        if i in cnt:
            cnt[i]+=1
        else:
            cnt[i]=1
    return cnt
a = list(map(int,input().split()))
cnt = solve(a)
for i in cnt:
    print(f"{i}:{cnt[i]}")