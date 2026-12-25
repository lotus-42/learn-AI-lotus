a = eval(input())
def way1(a:list)->None:
    for elem in a[::-1]: #需要倒着删除，不然下标会乱
        if isinstance(elem,str):
            a.remove(elem)
    a.sort()
    for i in a:
        print(f"{i}",end = " ")
    
def way2(a:list)->None: #或者创建一个副本
    res =[]
    for elem in a:
        if  isinstance(elem,int):
            res.append(elem)
            
    res.sort()
    for i in res:
        print(f"{i}",end =" ")
    
way1(a) 
print()
way2(a)