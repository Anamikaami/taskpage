# # function-Block of statements
# code reusability

# def function_name(parameters):
#     Block
# function_name(arguments)
# a=10
# b=20
# s=a+b
# print(s)

# def find_sum():  #function definition
#     a=2
#     b=3
#     s=a+b
#     print(s)

#     find_sum()  #function call
#     #find_sum


#     def find_sum(a,b):
#         s=a+b
#         print(s)
#         find_sum(2,3)
#         find_sum(10,20)
#         find_sum([1,2,3],[2,5,8])


# def find_sum(x,y):
#     s=x+y
#     print(s)    #scope of a variable-local,global

# find_sum(2,3)
# print(s)

# def find_sum(x,y):
#     s=x+y
#     return s
#     print("bye")
# sum=find_sum(3,4)
# print(sum)
# print(find_sum(2,3))


#keyword arguments
# def student(name="asd",place="kochi"):    #default parameter value
#     print(f"Name:{name}\nPlace:{place}")

# student("abc","calicut")
# student("calicut","abc")
# student(place="calicut",name="abc") #keyword
# student(name="xyz")
# student()


# #arbitary arguments  *args
# def find_sum(*args):
#     return sum(args)
# print(find_sum(2,3))
# print(find_sum(2,3,3,4))
# print(find_sum(2,3,4,5,6,6))


#arbitary keyword arguments  **kwargs
# def student(**kwargs):
#     return kwargs
# print(student(name="abc",place="calicut"))
# print(student(name="xyz",place="calicut",age=23))

# import module1
# print(module1.find_sum())
# print(module1.find_sum(1,2))
# print(module1.find_sum(3,4,5))


# import package1.module2
# print(package1.module2.find_sum(2,3))
# from package1 import module2
# print(module2.find_sum(2,3))


# #lambda function- anonymous function/a function without a name
#any no of arguments, only one expression
# lambda arguments:exp
# f=lambda x,y:x+y
# print(f(2,3))

# l=[10,11,12,13,14,15]
# result=[]
# for i in l:
#     if i%2==0:
#         result.append(i)
# print(result)

# #map()
# l=[10,11,12,13,14]
# print(list(filter(lambda i:i%2==0,l)))
# print(list(map(lambda i:i%2==0,l)))
# print(list(map(lambda i:i**2,l)))
# # reduce()

# l=[1,2,3,"a","b","c"]
# def duplicate_count(l):
#     d={}
#     if isinstance(l,list):
#         if l:
#             for i in l:
#                 d.update({i:l.count(i)})
#                 print(d)
#         else:
#             print(d)
#     else:
#         print("invalid")


#function
# built-in functions
# user-defined function
# lambda function
# Recursive function

# n=int(input("enter the number:"))
# fact=1
# for i in range(1,n+1):
#       if n!=0:
#         fact=fact*i
# print(f"fact:{fact}")  
    
#Factorial using recursion
# num=int(input("enter the number:"))
# def find_factorial(num):
#     if num==0 or num==1:
#         return 1
#     else:
#         return num*find_factorial(num-1)
# print(find_factorial(num))

# l=[10,20,30,40,50]  # enumerate used for counting the iteration returns in tuple format
# print(list(enumerate(l,1))) #(list,start)


#doc string __doc__
# during function calling doc returns the function's use
# num=int(input("enter the number:"))
# def find_factorial(num):
#     '''
#     returns the factorial of a number
#     '''
#     if num==0 or num==1:
#         return 1
#     else:
#         return num*find_factorial(num-1)
# print(find_factorial(num))
# print(find_factorial.__doc__)

#phone book
# d={}
# 1.add-name,phone
# 2.view-name
# 3.update-name or phone
# 4.delete-name
# 5.exit
# d={}
# def 


#iterables-list,set,tuple,dict,string
# #iterators
# l=[10,20,30,40,50]
# iter_obj=iter(l)
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))
# print(next(iter_obj))

#Generators -used to generate iterators
#yield is a generator function 
# def get_numbers():
#     yield 1
#     yield 2
# iter_obj=get_numbers()
# print(next(iter_obj))
# print(next(iter_obj))

# max=5
# def generate_numbers(m):
#     for i in  range(1,max+1):
#      yield i
# iter_obj=generate_numbers(max)
# # print(next(iter_obj))
# # print(next(iter_obj))
# # print(next(iter_obj))
# # print(next(iter_obj))
# # print(next(iter_obj))
#        # or
# for i in iter_obj:
#    print(i)

# Decorators
# def decorator(fun):
#     def wrapper():
#         print("before execution")
#         fun()
#     return wrapper
# @decorator
# def greeting():
#     print("hello")
# greeting()

#phone book
# d={}
# 1.add-name,phone
# 2.view-name
# 3.update-name or phone
# 4.delete-name
# 5.exit
# d={}
# def 



# phonebook={}
# choice=0
# while choice !=5:
#   choice=int(input("1.add ,2.view,3.update,4.delete,5.exit"))
#   if choice==1:
#     name=input("enter name:")
#     place=input("place:")
#     age=int(input("age:"))
#     ch=0
#     li=[]
#     while ch!=2:
#      phoneno=int(input("phoneno:"))
#      ch=int(input("1.add more:,2.stop:"))
#      li.append(phoneno)
#      dict={"name":name,"place":place,"phoneno":li}
#      phonebook.update({name:dict})
#   elif choice==2:
#        name=input("enter the name:")
#        exist=phonebook.get(name)
#        if exist!=None:
#           print(exist)
#        else:
#            print("not found")
#   elif choice==3:
#        name=input("enter the name:")
#        if exist!=None:
#           phoneno2=int(input("enter the phonenumber:"))
#           exist["phoneno"].append(phoneno2)
#           phonebook.update({name:exist})
#        else:
#            print("user not found")  
#   elif choice==4:
#        name=input("enter the number:")
#        exist=phonebook.get(name)
#        if exist!=None:
#            phonebook.pop(name)
#        else:
#           print("user not found")
#   elif ch==5:
#        break
#   else:
#       print("invalid")


#perfect number
  
# def perfect_no(n):
#     if n<1:
#         return False
#     sum=0
#     for i in range(1,n):
#         if n%i==0:
#             sum=sum+i
#     if sum==n:
#         print("perfect number")
#     else:
#         print("not perfect number")
# n=int(input("enter the number:"))
# perfect_no(n)



