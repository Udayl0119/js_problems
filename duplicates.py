# def duplicate(arr):
#     print(set(arr))
# duplicate([1,2,3,2,1,2,3,4,5,5,7])


def duplicate(arr):
    ar=[]
    for i in arr:
        if i not in ar:
            ar.append(i)
    return ar
print(duplicate([1,2,3,2,1,2,3,4,5,5,7]))