# palindrome

def pal(atry):
    af=""
    for i in range(len(atry)-1,-1,-1):
        af+=atry[i]
    if atry==af:
            return "pal"
    else:
            return "no pal"
    
print(pal("mam"))