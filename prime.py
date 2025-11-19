# prime

def prime(n):
    for i in range(2,n):
        if n%i==0:
            return "not prime"
        else:
            return "It is prime"
print(prime(29))