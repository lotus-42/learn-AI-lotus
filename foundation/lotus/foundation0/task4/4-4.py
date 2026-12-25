def isprime(x):
    if x<=1:
        return False
    if x==2:
        return True

    if x%2==0:
        return False
    else:
        for i in range(3,x,2):
            if x%i==0:
                return False
    return True

a = int(input())
if isprime(a):
    print("YES")
else:
    print("NO")