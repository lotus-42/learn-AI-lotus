dic ={
    "38472356":"li",
    "01748653":"chen",
    "93874392":"wang",
    "39889344":"zhao",
}
#用删除来做的话用.pop(),同时不能在遍历字典时删除，可以遍历它的副本
res ={}
for i in dic :
    if int(i) %2!=0:
        res[i] = dic[i]
for i in res:
    print(f"{i}:{res[i]}")