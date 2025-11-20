import math
# 1. Write a function to add two numbers.
def ad(a):
    return sum(a)

print(ad([1, 2, 4]))

# 2.Write a function to return the square of a number.

def sr(n):
    return n*n
print(sr(2))

# 3.Write a function that returns the maximum of three numbers.

def maxx(a,b,c):
    return max(a,b,c)
print(maxx(1,2,3))

# 4.Write a function that checks if a number is even or odd.

def even(n):
    if n%2==0:
        return "even"
    else:
        return "not even"
print(even(2))


# 5.Write a function to count vowels in a string.

def vow(strr):
    count=0
    vowels="aeiouAEIOU"
    
    for i in strr:
        if i in vowels:
            count +=1
    return count
print(vow("udayaaaiouoUIUIUI"))


# 6.Write a function to check if a string is palindrome.
# way:1
def pal(strr):
    str1= strr[::-1]
    if str1==strr:
        return "pal"
    else:
        return "no pal"
print(pal("mam"))

# way:2

def pal(strr):
    str1=""
    for i in range(len(strr)-1,-1,-1):
        str1 +=strr[i]
    if str1==strr:
        return "pal"
    else:
        return "no pal"
print(pal("1221"))


# 7.Write a function to return factorial of a number.

def fac(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fac(n-1)
print(fac(5))
# 8.Write a function to reverse a string.

def rev(str):
    return str[::-1]
print(rev("uday"))

# 9.Write a function to convert Celsius to Fahrenheit.

def ctof(c):
    return (c*9/5)+32
print (ctof(100))


# 10.Write a function that returns the sum of all numbers in a list.

def ss(a):
    return max(a)
print(ss([1,2,3]))

# 13.Write a function to return the nth Fibonacci number.

def Fibonacci(n):
    if n<0:
        return 1
    else:
        return Fibonacci(n-1) + Fibonacci(n-2)
print(Fibonacci(5))

# 14.Write a function to remove duplicates from a list.
def dup(li):
    return set(li)
print(dup([1,2,4,3,3,2,3,2,3]))

# 15.Write a function to check if two strings are anagrams.
def ana(str1,str2):
    if len(str1)!=len(str2):
        return "not anagrams"
    str11=sorted(str1)
    str22=sorted(str2)
    if str11!=str22:
        return "not anagrams"
    else:
        return "anagrams"
print(ana("listen","sileni"))

# 16.Write a function that takes a list and returns a new list with only even numbers.

def liii(li):
    a=[]
    for i in li:
        if i%2==0:
            a.append(i)
    return a
print(liii([1,2,3,4]))

# 17.Write a function that counts words in a sentence.

def co(str):
    le=str.split(" ")
    return len(le)
print(co("uday kiran reddy"))
    
# 18.Write a function that returns index of an element in a list.
def ii(li,element):
    for i in range(len(li)):
        if li[i]==element:
            return i
    return "ele not found"
print(ii([1,2,3,4],2))

# 19.Write a function to print multiplication table of a number.
def tab(n):
    for i in range(1,11):
        print(n, "x", i, "=", n * i)
tab(2)
        
# 20.Write a function to sum digits of a number.
def nn(n):
    result=0
    while n>0:
        num=n%10
        result+=num
        n=n//10
    return result 
print(nn(123))

# 21.Write a function that accepts variable-length arguments using *args and returns their sum.

def su(*args):
    return sum(args)
print(su(1,2,3,4))


# 22.Write a function that accepts key-value arguments using **kwargs and prints them.

def all(**kwargs):
    return kwargs
print(all(a="ufay",b="22"))

d1={"a":"uday","b":22}
d2={"b":2,"c":"kiran"}


ca={**d1,**d2}
print(ca)

# 23.Write a recursive function to find gcd of two numbers.

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(8, 18))

# 24.Write a recursive function to calculate power (x^n).

def power(base ,exponent):
    if exponent==0:
        return 1
    else:
        return base*power(base,exponent-1)

print(power(2,3))

# 25.Write a function to find common elements between two lists.

def common(l1, l2):
    result = []
    for x in l1:
        if x in l2:
            result.append(x)
    return result

print(common([10, 30, 20], [20, 40, 30]))

# 26.Write a function that returns list of unique elements preserving order.

def unique(lst):
    seen = set()
    result = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result

print(unique([1, 2, 2, 3, 1, 4]))

# 27.Write a function to generate first N prime numbers.

def primes(n):
    for num in range(2, n+1):
        prime = True
        for i in range(2, int(num**0.5)+1):
            if num % i == 0:
                prime = False
                break
        if prime:
            print(num)

primes(50)
# 28.Write a function to return all divisors of a number.

def di(n):
    for i in range(1,n+1):
        if n%i==0:
            print(i)
            
        
di(18)

# 29.Write a function to check if a number is Armstrong number.

def amg(n):
    a = str(n)
    aa = len(a)
    total = 0

    for i in a:
        total += int(i) ** aa

    return total == n

print(amg(231))


# 30.Write a function to count uppercase, lowercase, digits, and special characters in a string.

def count_chars(s):
    upper = lower = digit = special = 0

    for ch in s:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digit += 1
        else:
            special += 1

    return {
        "uppercase": upper,
        "lowercase": lower,
        "digits": digit,
        "special": special
    }

print(count_chars("AbcD123!@"))


# 31.Write a function that returns the second largest element in a list.

def sec(ls1):
    aa=sorted(ls1)
    return aa[-2]
print(sec([1,2,3,2,4,455,67]))


# 32.Write a function to remove all special characters from a string.

def remove_special_chars(s):
    result = ""
    for ch in s:
        if ch.isalnum():
            result += ch
    return result
print(remove_special_chars("duay@$%^1234RGACF#$%^&"))

# 33.Leap year

def is_leap_year(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

print(is_leap_year(2000))  
print(is_leap_year(1900))  


# 34.Write a function that takes a list of numbers and returns a list of squares using map().

def squares(nums):
    return list(map(lambda x: x*x, nums))

print(squares([1,2,3,4])) 


# 35.Write a function that returns another function (closure).

def outer(msg):
    def inner():
        print(msg)
    return inner

my_func = outer("Hello, uday")
my_func()

