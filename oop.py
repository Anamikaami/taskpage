#object oriented programming--oop
# concepts in oop 
# real world entities

# class,object,inheritance,polymorphism,encapsulation,abstraction,constructor
# destructor,self,method overloading,overriding

# programming paradigm-
# #object-attributes- variable -  (name,age,place)
# #       behaviours-method/function - (functionality)

# class Student:  #blueprint of object/template of object
#     def personal_info(self):  #current object
#         print("student info")

# stud1=Student()  #object-instance of class
# stud2=Student()
# stud1.personal_info()
# stud2.personal_info()

# class Mobile:
#     def calling(self):
#         print("calling...")

#     def messaging(self):
#         print("messaging")

# class Laptop:
#     def gaming(self):
#         print("gaming...")
#     def coding(self):
#         print("coding...")

# mob1=Mobile()
# mob2=Mobile()
# mob1.calling()
# mob1.messaging()

#types of variable
#instance variable,class variable/static variable

#constructor- used for iniializing variables
#__init__() - it executes when an object is created

# class Student: #blueprint of object/template of object
#     institution="luminar" #class variable
#     def __init__(self,name,age,):
#         self.name=name #instance variable stud1.name="abc"  stud2.name="xyz"
#         self.age=age   #instance variable stud1.age=23      stud2.age=22

#     def personal_info(self):
#         print(f"Name:{self.name}\nAge:{self.age}\ninstitution:{self.institution}")

# stud1=Student("abc",23) #object-instance of class
# stud2=Student("xyz",22,)
# stud1.personal_info()
# stud2.personal_info()
# print(stud1.institution)
# print(Student.institution)
# stud1.name="qwerty"
# print(stud1.name)
# stud1.personal_info()
# Student.institution="luminar technolab"
# print(stud2.institution)


# Bank-account,deposit,withdraw
# account()-info-name,account_no,current balance-1000
# deposit(1000)-current_balance=2000
# withdraw(500)-current_balance=1500
# withdraw(3500)-current balance not sufficient

# class Bank_account:
#     current_balance=10000
#     def __init__(self,name,account_no):
#         self.name=name
#         self.account_no=account_no
#     def personal_info(self):
#         print(f"Name:{self.name}\nAccount_no:{self.account_no}\nCurrent_balance:{self.current_balance}")

#     def deposit(self,amount):
#         self.current_balance=self.current_balance+amount
#         print(f"credited {amount} in your account\n balance:{self.current_balance}")
#     def withdraw (self,withdramount):
#         if self.current_balance>=withdramount:
#             self.current_balance=self.current_balance-withdramount
#             print(f"debited {withdramount} in your account\n balance:{self.current_balance}")
#         else:
#             print("insufficient balance")

# account=Bank_account("Anamika",900473872667)
# account.personal_info()
# account.deposit(1000)
# account.withdraw(2000)
        

#Types of methods
# instance method
# class method
# static method

# class Student:
#     instituition="Luminar"
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def student_info(self):  #instance method
#         print(f"Name:{self.name}\nAge:{self.age}\ninstituition:{self.instituition}")

# @classmethod
# def change_instituition(cls):
#     # Student.instituition="Luminar technolab"
#     cls.instituiton-"luminar"
#     print(Student.instituition)

# @staticmethod
# def info():
#     print("static method")

# s1=Student("A",23)
# s1.student_info()
# Student.change_instituition()
# s1.change_instituition()
# s1.info()
# Student.info()


#inheritance
# single level

# class Parent:
#     def parent_features(self):
#         print("parent features")

# class Child(Parent):
#     def child_features(self):
#         print("child features")
# c1=Child()
# c1.child_features()
# c1.parent_features()


# # multi level
# class Gparent:
#     def grand_parent_features(self):
#         print("grand parent features")
# class Parent(Gparent):
#     def parent_features(self):
#         print("parent features")

# class Child(Parent):
#     def child_features(self):
#         print("child features")
# c1=Child()
# c1.child_features()
# c1.parent_features()
# c1.grand_parent_features()


# # multiple

# class A:
#     pass
# class B:
#     pass
# class C(B,A):
#     pass

# # hierarchical
# class A:
#     pass
# class B(A):
#     pass
# class C(A):
#     pass

# hybrid

# class Person:
#    def __init__(self,name,age):
#        self.name=name
#        self.age=age

#    def person_info(self):
#        print(f"Name:{self.name}\nAge:{self.age}")

# class Student(Person):
#     def __init__(self,sub1,sub2,name,age):
#         self.sub1=sub1
#         self.sub2=sub2
#         self.total=0
#         #super().__init__(name,age)  super is used to derive from parent
#         Person.__init__(self,name,age)

#     def total_marks(self):
#         self.total=self.sub1+self.sub2
#         print(f"Total marks:{self.total}")

#     def student_info(self):
#         print(f"Name:{self.name}\nAge:{self.age}\nTotal marks:{self.total}")

# stud1=Student(23,24,"abc",23)
# stud1.total_marks()
# stud1.student_info()



# Ekart
# cart_items=[(item1,2),(item2,1)]
# add_to_cart(item,quantity) #method
# cart_list()-list
# cart_count()-count
# total_quantity-3

# class Ekart:
#     def __init__(self):
#         self.cart_item=[]
#     def add_to_cart(self,item,quantity):
#         self.cart_item.append((item,quantity))
#     def cart_list(self):
#         print( self.cart_item)
#     def cart_count(self):
#         print(len(self.cart_item))
#     def total_quantity(self):
#         total=0
#         for i in self.cart_item:
#             total+=i[1]
#         print(total) 

# c1=Ekart()
# c1.add_to_cart("item1",2)
# c1.add_to_cart("item2",3)
# c1.add_to_cart("item3",4)
# c1.cart_list()
# c1.cart_count()
# c1.total_quantity()


#Polymorphism  same function different form il execute cheyya
# from multipledispatch import dispatch
# class A:
#     @dispatch(int,int) 
#     def find_sum(a,b):
#         print(a+b)
#     @dispatch(int,int,int)
#     def find_sum(a,b,c):
#         print(a+b+c)
#     @dispatch(str,str)
#     def find_sum(a,b):
#         print(a+b)

# a1=A()
# a1.find_sum(2,3)
# a1.find_sum(2,3,4)
# a1.find_sum("good","morning")


#method overriding -

# class Parent:
#     def find_sum(self,a,b):
#         print(a+b)

# class Child:
#     #pass
#     def find_sum(self,a,b,c):
#         print(a+b+c)

# c1=Child()
# c1.find_sum(2,3,5)

#operator overloading
# print(1+2)
# print(int.__add__(1,2))
# print("a"+"b")
# print([1,2,3]+[4,5,6])


# + __add__()
# - __sub__()
# < __lt__()
# > __gt__()
# = __eq__()

# class A:
#     def __init__(self,num):
#         self.num=num  #a1.num=10 a2.num=20
#     def __add__(self,other):
#         return self.num+other.num
#     def __sub__(self,other):
#         return self.num-other.num
#     def __gt__(self,other):
#          if self.num>other.num :
#              return True   
# a1=A(50)
# a2=A(20)
# print(a1+a2)
# print(a1-a2)
# print(a1>a2)
# if a1>a2:
#     print(f"{a1.num} is large")
# else:
#      print(f"{a2.num} is large")

#encapsulation:related methods and attributes block aakki vekka for access limiting
# access specifiers-public,private,protected
#_variable_name:single private
#__variable_name:double strictly private
# class Bank:
#     def __init__(self,name):
#         self.name=name
#         self.balance=1000

#     def account_info(self):
#         print(f"account info:{self.name}\nbalance:{self.balance}")

#     def deposit(self,amount):
#         self.__balance=amount
#         print(self.__balance)
# account1=Bank("A")
# account1.account_info()
# account1.deposit(3000)

#abstract -hiding complex  internal impelementation from user
# ABC=abstract base class
# from abc import ABC,abstractmethod
# class Polygon(ABC):
#     @abstractmethod
#     def no_of_sides(self):
#         print("polygon sides")

#     def info(self):
#         print("polygon info")
        
# class Triangle(Polygon):
#     def no_of_sides(self):
#         print("3 sides")

# class Rectangle(Polygon):
#     def no_of_sides(self):
#         print("4 sides")

# # p1=Polygon()
# # p1.no_of_sides()
# t1=Triangle()
# t1.no_of_sides


#destructor -used to delete instance 

# class A:
#     def __init__(self):
#         print("constructor method")

#     def info(self):
#         print("instance method")

#     def __del__(self):
#         print("destructor method")
# a1=A()
# a1.info()

#exception handling
#user-defined exception

class ValueSmallError(Exception):
    pass

class ValueLargeError(Exception):
    pass

n=10
while True:
    num=int(input("enter the number"))
    try:
        if num<n:
            raise ValueSmallError
        elif num>n:
            raise ValueLargeError
        else:
            print("correct")
            break
    except ValueSmallError:
            print("value small")
    except ValueLargeError:
            print("value large")
    

#list ile largest element find cheyyanulla class


# class Largest:
#     list=[10,20,30,40,50]
#     max=0
#     def __init__(self):
#         pass

#     def largest_number(self):
#         for i in Largest.list:
#             if i>=Largest.max:
#                 Largest.max=i
#         print(Largest.max)

# l1=Largest()
# l1.largest_number()


# qustn
# class-Student
# name,marks_list

# find_average-80
# find_grade
 
# >=90 - A 
# >=80 -B 
# >=70 -c 
# >=60 -D 
# below 60 - fail 

# class Student :
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks_list=marks
#     def find_avg(self):
#         return sum(self.marks_list)/len(self.marks_list)
    
#     def find_grade(self):
#         avg=self.find_avg()
#         if avg>=90:
#             print("A grade")
#         elif avg>=80:
#             print("B grade")
#         elif avg>=70:
#             print("C grade")
#         elif avg>=60:
#             print("D grade")
#         else:
#             print("failed")


       
       