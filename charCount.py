def cc(strr):
    count={}
    for i in strr:
        if i in count:
            count[i] +=1
        else:
            count[i]=1
    return count
print(cc("uday"))