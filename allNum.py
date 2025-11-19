def aa(n):
    result = 0
    while n > 0:
        num = n % 10
        result = (result * 10) + num
        n = n // 10
    return result

print(aa(123))
