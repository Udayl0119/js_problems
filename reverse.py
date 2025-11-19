# reverse without using alicing

def rev(string):
    ne=""
    for i in range(len(string)-1,-1,-1):
        ne += string[i]
        # print(ne)
    return ne

print(rev("uday"))
        
        