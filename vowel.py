# vowels

def vo(stri):
    count=0
    vowels="aeiouoAEIOU"
    for ch in stri:
        if ch in vowels:
            count += 1
    return count
print(vo("udayAIEo"))