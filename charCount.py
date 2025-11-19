# def cc(strr):
#     count={}
#     for i in strr:
#         if i in count:
#             count[i] +=1
#         else:
#             count[i]=1
#     return count
# print(cc("uday"))


# def on():
#     a=100
#     def b():
#         a=21
#         print(a)
#     b()
# on()


# n=[1,2,3,4]

# m= list(filter(lambda x:x%2==0,n))

# print(m)


# def outer(name):
#     def inner():
#         print("Hello",name)
#     return inner
    
# aaa=outer("uday")
# aaa()

# def wrapper(func):
#     def inner():
#         print("before")
#         func()
#         print("after")
#     return inner

# @wrapper
# def greeet():
#     print("hi")
# greeet()


# a=[1,2,3,4]
# b=tuple(a)
# print(b)
# c=[val*2 for val in b]
# print(c)
# b[0]=12
# print(b)

d={"name":"uday","age":98}
if "name" in d:
    print(d["name"])