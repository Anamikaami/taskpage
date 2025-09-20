# print('welcome') #function call 
# print('hello world')

# print('hello','hii')
# #variable named memory location
# name="abc"
# print(name)
# #dynamically typed language


# #identifiers -variable,function name,class name

# #user defined function
# num1=10
# def find_sum(): #snake case
#     pass
#function findsum() { #camelcase

##}

# name=input('enter the name:')
# age=input('enter the age:')
# print('my name is',name,'my age is',age)
# name=input('enter the name:')
# age=input('enter the age:')
# # print(type(name))
# # print(type(age))
# print('my name is ' + name + 'my age is' + age)



# n1=int(input("enter the first number"))
# n2=int(input("enter the second number"))
# # print(n1+n2)
# # type conversion
# print(int(n1)+int(n2))
# str-string
#int- integer
#float
# num=10.5
# print(type(num))
# # bool-true,False

#_________________________________________________________________________________
# # tuple-
# student="abc"
# # students=["abc", "xyz"]  #list
# # print(type(students))
# students=("abc", "xyz")  #tuple
# print(type(students))
# students={"abc", "xyz"}  #set
# print(type(students))
# students={"abc":"xyz"}   # dictionary
# print(type(students))
# c1=3+5j
# print(type(c1))

#Data types
#str(),int(),float(),complex(),list(),dict(),set(),bool()
# numbers int,float,complex


# n1=int(input("enter the first no"))
# n2=int(input("enter the second no"))
# print("sum of",n1, "and" ,n2 ,"is",( n1+n2))
# print("sub of",n1, "and" ,n2, "is", (n1-n2))
# print("mul of",n1, "and" ,n2, "is" ,(n1*n2))
# print("div of",n1, "and" ,n2,"is" ,(n1/n2))

# print(f"div of {n1} and {n2} is {n1/n2}")  formatting  placeholder



#swap using third variable
# a=10
# b=5
# c=a
# a=b
# b=c
# print(f"a={a}")
# print(f"b={b}")

#without using a third variable
# a=10
# b=5
# a=(a+b)
# b=(a-b)
# a=(a-b)
# print(f"a={a}")
# print(f"b={b}")


#               #operators
#               arithmetic operator
# n1=10
# n2=2
# print(n1+n2) #12
# print(n1-n2) #8
# print(n1*n2) #20
# print(n1/n2) # 3.333
# print(n1//n2) #3
# print(n1**n2) #1000
# print(n1%n2)  #1


#  # relational operator ==,!=,<,>,>=,<=
# n1=10
# n2=10
# print(n1>n2)
# print(n1==n2)
# print(n1!=n2)
# print(n1<=n2)
 
# # assignment operator +=,-=,=
# a=10
# a=a+1 #a=11
# a+=1 #a=11+1=12
# a-=2 #a=12-2=10
# print(a)

# a=10
# a**=2
# print(a)

#logical operator
# n1=10
# n2=10
# print(n1<20 and n2<5)
# T-T =True
# T-F=False
# F-T=False
# F-F=false

# T-T=True
# T-F=True
# F-T=True
# F-F=False



# bitwise operator

# # 0001 &
# # 0001
# # 0000
 

# membership operator-in,not in
# list=[10,20,30,40]
# print(100 not in list)


# identity operator  - is, is not
# a=10
# b=10
# print(a is b)

# operators
# arithmetic operators - +,-,*,/,//,%,**
# relational operator  - <,>,<=,>=,==,!=
# assignment operator  - =,+=,-=,*=,**=,/=,//=
# logical operator     - and,or,not
# bitwise operator     -& | ~
# membership operator  - in,not in
# identity operator    - is , is not



# conditional statements - if,else,elif
# if condition1:
#     block1
# elif condition2
#      block2
# else
#      block3

# name=input("enter the name:")
# age=int(input("enter the age"))
# if age>=18:
#     print(f"{name} can vote")
# else:
#     print(f"{name} cannot vote")


    #largest of 2 numbers
# n1=int(input("enter the first number"))
# n2=int(input("enter the second number"))
# if n1>n2:
#    print(f"{n1} is greater")
# else:
#     print(f"{n2} is greater")


#Largest of three numbers
# n1=int(input("enter the first number"))
# n2=int(input("enter the second number"))
# n3=int(input("enter the third number"))
# if n1>n2 and n1>n3:
#     print(f"{n2} is greater")
# elif n2>n3:
#     print(f"{n2} is greater")
# else:
#     print(f"{n3} is greater")


#print to  check a number is divisble by 5,2 or not
# n1=int(input("enter the first number"))
# if n1%5==0:
#     if n1%2==0:
#          print(f"{n1} is div by 5 and 2")
#     else:
#          print(f"{n1} is div by 5 but not by 2")
# else:
#      if n1%2==0:
#          print(f"{n1} is div by 2 and not by 5")
#      else:
        
#          print(f"{n1} is not div by 5 and  2 ")



#Looping statements:for,while
# for(initialization;condition;increment/decrement)

# for i in range(1,6,1):
#      print(i)
# for i in range(1,6): 
#      print(i)
# for i in range(5):
#      print(i)
# for i in range(5):
#      for i in range(5):
#          print("*",end=" ")
#      print()

# for i in range(4):
#     print("*",end="")
#     print("*")


# for i in range(5):
#     print("*",end=" ")
# # print()
# # for i in range(5):
# #     print("*",end=" ")
# print()

# for i in range(5):
#     for i in range(5):
#       print("*",end=" ")
#     print()
# #______________________________________________

# for row in range(5):
#     for col in range(row+1):
#         print("*",end=" ")
#     print()

# for row in range(5):                               
#     for col in range(row+1):
#         print(col+1,end=" ")
#     print()

# n=5
# for row in range(n):
#     for col in range(n-row):
#         print("*",end=" ")
#     print()




# square pattern
# for row in range(5):
#     for col in range(5):
#         if(row==0 or row==4 or col==0 or col==4):
#           print("*",end=" ")
#         else:
#            print(" ",end=" ")
#     print()

# #o
# for row in range(5):
#     for col in range(5):
#        if ((row==0 or row==4) and col!=0 and col!=4) or ((col==0 or col==4) and row!=0 and row!=4) :
#           print("*",end=" ")
#        else:
#            print(" ",end=" ")     
#     print()


# #D
# for row in range(5):
#     for col in range(5):
#         if ((row==0 or row==4)and col!=4) or ((col==0 or col==4) and row!=4 and row!=0):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# #A
# for row in range(5):
#     for col in range(5):
#         if(row==0 and col!=0 and col!=4) or ((col==0 or col==4) and row!=0 ) or (row==2):
#           print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# for row in range(5):
#     for col in range(5):
#         if(row==0 and col!=0) or (row==4 and col!=0) or (col==0 and row!=0 and row!=4):
#           print("*",end=" ")
#         else:
#           print(" ",end=" ")
#     print()

# for row in range(5):
#     for col in range(5-row):
#              print(" ",end=" ")
#     for col in range(row+1):
#             print("*",end=" ")
#     print()


#__________________________________________________________
# for row in range(5,0,-1): #range(n)
#     for col in range(row):  #(n-row) 
#         print("*",end=" ")
#     print()


# for row in range(5):                                 
#     for col in range(row+1):
#         print(col+1,end=" ")
#     print()
      

# # print D

# for row in range(5): 
#     for col in range(5):
#       if ((row==0 or row==4) and col!=4) or (col==4  and row!=0 and row!=4) or col==0:
#             print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()



# for row in range(5): 
#     for col in range(5):
#       if (row==0 or col!=0 and col!=4 ) or row==4:
#             print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()


# for row in range(5): 
#     for col in range(5):
#       if (row==0 and col!=0 and col!=4 ) or (row==4 and col!=4 and col!=0) or (col==0 and row!=0 and row!=4) or (col==4 and row!=4 and row!=0):
#         print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()


# for row in range(5): 
#     for col in range(5):
#       if (row==0 and col!=0 and col!=4 ) or (row==4 and col!=4 and col!=0) or (col==0 and row!=0 and row!=4) or (col==4 and row!=4 and row!=0):
#         print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()



# for row in range(5): 
#     for col in range(5):
#       if ((row==0 or row==4) and col!=0 )and col!=0 and col!=4) or (col==0 or col==4 ) and row!=0 :
#             print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()

 

# for row in range(5): 
#     for col in range(5):
#       if ((row==0 or row==4) and col!=0) or ((col==0) and row!=0 and row!=4) :
#             print("*",end=" ")
#       else:
#             print(" ",end=" ")
#     print()


# n=5
# for row in range(n): 
#     for col in range(row+5):
#         print(" ",end=" ")
#     for col in range(n-row) :
#         print("*",end=" ")
#     print()





# A=[11]
# a=[11]
# print(id(A))
# print(id(a))
# print(A==a) #compare datas
# print(A is a) #compare object


# class StudentList: #pascal case
#     pass


# def find_sum(): # snake case
#     pass

#Indexing - positive indexing 0,1,2 counts from left side
#         -negative indexing -1,-2,-3 counts from right side
# a=100 #int is not iterable
# name="hello" #string is iterable,immutable
# print(name)
# print(name[0]) #o/p we will get h
# print(name[1]) # we will get e
# print(name[4])
# print(name[-1])
#name[0]="x" # we cant replace the string value means immutable
# print(name)

#slicing
# name="hello"
# print(name)  #hello
# print(name[0])#h
# #slicing
# print(name[0:2:1])
# name1="python programming"
# print(name1[0:6:1])
# print(name1[0:]) #end vare print cheyth kittum
# print(name1[0:6])
# print(name1[0:])
# print(name1[:])
# print(name1[::])
# print(name1[::-1])

# string methods
# str1="python programming"
# # # print(str1.upper())
# # # print(str1.lower())
# # # print(str1.title())       
# # # print(str1.capitalize())
# # # print(str1.upper())
# # # print(str1.swapcase())
# # # print(str1.replace())
# print(str1.replace("p","*",1))
# print(str1.replace("p","*",2))

# to print python *rogramming
# s="python programming"
# first=s[0]
# s2=s.replace(first,"*")
# print(s[0]+s2[1:])

#-----------------------------------------------------

# s="python programming"
# print(s.startswith("p"))
# print(s.startswith("python programming"))
# print(s.endswith("ig"))
# print(s.isupper())
# print(s.islower())
# print(s.isalpha())
# print(s.isnumeric())
# print(s.isalnum())
# print(s.isspace())

#s="abc@123" to print the count of alphabbets,numbers,space,special characters
# s="abc@123"
# alpha=0
# num=0
# space=0
# special=0
# for i in s:
#     if(i.isalpha()):
#        alpha+=1
#     elif(i.isnumeric()):
#        num+=1
#     elif(i.isspace()):
#        space+=1
#     else:
#        special+=1
# print(f"alpha:{alpha}")
# print(f"num :{num}")
# print(f"space :{space}")
# print(f"special :{special}")



# s="eat",result="eating" if length of s>=3
# s="eating",results="eatingly" if length of s>=3
# s="at",results="at" if length of s<3

# s="eat"
# if len (s)>=3:
#     if s.endswith("ing"):
#         print(s+"ly")
#     else:
#      print(s+"ing")
# else:
#    print(s)



# num=0
# for row in range(5): 
#     for col in range(row+1):
#         print(num+1,end=" ")
#         num=num+1
#     print()

# ____________________________________

#to count string
# s="hello"
# # print(s.count("h"))
# # print(s.count("l"))
# # print(s.index("h"))
# # print(s.index("l"))
# # print(s.find("z"))

# print(s.center(10,"*"))
# print(s.ljust(10,"*"))
# print(s.rjust(10,"*"))


# n="1234567890"
# s=(n[0:4])
# print(s.ljust(10,"*"))

# ac="1234567890"
# print(ac[0:4].ljust(len(ac),"*"))



#list  - mutable,iterable,ordered data type

# list1=[1,2,3,4,"a",True]

# list=[100,200,300,400,500]
# print(list[0])
# print(list[-1])
# print(list[0:2:1])
# list[0]="python"
# print(list)


#list methods

# list=[100,200,300,400,500]
# list.append("python")
# list.append("10")
# list.append([10,20,30])
# print(list)
# list.extend(["python"])
# list.extend("python")
# list.insert(1,10)
# print(list)


# list=[]
# for i in range(1,11,1):
#    list.append(i)
# print(list)

# list=[]
# num=1
# for i in range(0,10):
#     list.insert(i,num)
#     num+=1
# print(list)

#sum of numbers in a list
# sum=0
# list=[10,20,30,40,50]
# for i in list:
#     sum+=i
# print(f"sum={sum}")

#multiplication table
# n=int(input("enter the number:"))
# for i in range(1,11):
#     print(f"{i}*{n}={i*n}")

# n=[10,11,12,13,14,15]  
# even=[]
# odd=[]
# for i in n:
#     if (i%2==0):
#      even.append(i)
#     else:
#        odd.append(i)
# print(f"even:{even}")
# print(f"odd:{odd}")



# # largest element from the list
# numbers=[10,200,50,100,30,40]
# #reverse the given numbr without using built-in functions
# n=153
# rev=351



#largest from the list
# list=[10,200,50,100,30,40]
# max=list[0]
# for i in list:
#     if i>max:
#         max=i
# print(f"The largest number is {max}")



# reverse of given numbers
# n=int(input("enter a number:")) #153
# rev=0
# while(n>0):
#     temp=n%10       #remainder=3  temp=5
#     rev=rev*10+temp   # rev =3     rev=35
#     n=n//10           # n=153//10=15  n=
# print(f"reverse of number is {rev}")



# n=input("enter the number")
# a=len(n)
# for i in range(1,a+1):
#     print(n[-i],end="")


# numbers=[10,20,50,100,30,40]
# smallest=numbers[0]
# for element in numbers:
#     if element<smallest:
#         smallest=element
# print(smallest)


# i=1
# while i<=10:
#     print(i)
#     i+=1



#palindrome 
# num=int(input("enter the number:"))
# temp=num
# rev=0
# while(num>0):
#     rem=num%10
#     rev=rev*10+rem
#     num=num//10
# print(rev)
# print(num)
# if rev==temp:
#     print(f"{temp} is palindrome")
# else:
#     print(f"{temp} is not palindrome")

#count the number of digits
# num=int(input("enter the number:"))
# count=0
# while(num>0):
#     num//=10
#     count+=1
# print(f"count{count}")



#prime number or not
# num=int(input("enter the number:"))
# prime=True
# not_prime=0
# for i in range(2,num):
#     if num%i==0:
#         prime=False
#         break
# if prime :
#     print("prime") 
# else :
#     print("not prime")
       

#list removing elements
# list1=[10,20,30,40]
# #pop()
# list1.pop()
# list1.pop(0)
# print(list1)
# #remove()
# list1.remove(20)
# print(list1)
# del list1
#_______________________________________________________________


# list=[10,20,30,40,50,60]
# # list.reverse()
# # list.sort()
# # list.sort(reverse=False)
# # list.sort(reverse=False)
# # print(list)
# print(list.index(10))
# print(list.count(10))


# list1=[1,2,3,4]
# list2=list1
# list1[0]=10
# print(list1)
# print(list2)

# list2=list1.copy()
# list2[0]=10
# print(list1)
# print(list2)
# list1.clear()
# print(list1)


#list comprehension
#result=[exp for iter in iterable if condition]
# li=[10,11,12,13,14,15]
# result=[i for i in li if i%2==0]
# print(result)

# # result-[exp if condition else block for iter in iterable ]
# # result-[expl if conditioni else exp2 if condition else exp for iter in iterable
# result=["even" if i%2==0 else "odd" for i in li]
# result=[i**2 if i%2==0 else i**3 for i in li]
# print(result)

# numbers=[1,2,3,4,5]
# # #result=[(1,1),(2,4),(3,9),(4,16),(5,25)]  #answer
# # result=[(i,i**2) for i in numbers]
# # print(result)

# result=[(i,i**2) if i%2==0 else (i,i**3) for i in numbers]
# print(result)


# qstn whatsapp
# item=(input("enter the item:"))
# price=float(input("enter the price:"))
# overnight=int(input("overnight delivery(0==no,1==yes):"))
# if price < 10:
#     shipping=2.00
# else:
#     shipping=3.00
# total=price+shipping
# if overnight==1:
#    total=total+5
# print(total)




#Tuple
# tuple immutable
# tuple1=(1,2,3,4)
# tuple2=(10,)
# tuple3=10,20,30
# tuple4=()
# tuple5=tuple()
# print(type(tuple1),type(tuple2),type(tuple3))

# numbers=(10,20,30,40,50)
# for i in numbers:
#     print(i)

# numbers=(10,20,30,40,50)
# # print(numbers[1])
# # print(numbers[1:3])
# # print(numbers[1:3:1])
# # numbers[0]=100  cannot be modified or replaced


# list1=list(numbers)
# list1[0]=100
# numbers=tuple(list1)
# print(numbers)

# print(numbers.index(100))
# print(numbers.count(100))
# del

# #unpacking
# numbers


# numbers=(1,2,3,4)
# a,b,*c=numbers
# print(a)
# print(b)


#Dictionary 

#dictionary-mutable,ordered,duplicates not allowed
# dict1={key1:value1,key2:value2}
#keys-immutable,ordered,duplicate keys not allowed
#values-any datatype
# dict1={}  #empty dict
# dict2=dict()
# numbers=[10,20,30,40]
# person={"name":"abc","age":23,"place":"calicut","name":"xyz"}
# print(person["name"])
# person["place"]="kozhikode"
# print(person)

# #dict methods
# # get()
# print(person.get("name"))
# #keys
# print(person.keys())
# #values
# print(person.values())
# #items
# print(person.items())  tuple aaytt kittum

# for key in person:
#     print(person["name"])

# for key,value in person.items(): #[(name,abc),()]
#      print(key,value)


# person={"name":"abc","age":23,"place":"calicut","name":"xyz"}
# person["phone"]=7736122660
# # update
# person["place"]="kozhikode" 
# person.update({"place":"kozhikode"})
# person.update({"phone":7736122660})
# print(person)

# numbers=[10,20,30,10,40,50,30]
# dict1={}
# for i in numbers:
#     if i in dict1:
#       dict1[i]+=1
#     else:
#       dict1[i]=1     
# print(dict1)

# numbers=[10,20,30,10,40,50,30]
# result={}
# for num in numbers:
#     result.update({num:numbers.count(num)})
# print(result)



# numbers=[10,20,30,10,40,50,30]
# result={}
# for num in numbers:
#     if num not in result:
#         result[num]=1
#     else:
#         result[num]+=1
# print(result)




# dict={"n1":100,"n2":200,"n3":300,"n4":400}
# sum=0
# for i in dict:
#     sum+=dict[i]
# print(sum)


# list1=['one','two','three']
# list2=[1,2,3]
# result={}
# for i in range(len(list1)):
#      result.update({list1[i]:list2[i]})
# print(result)



# person.clear()
# print(person)

#or

# list1=['one','two','three']
# list2=[1,2,3]
# print(dict(zip(list1,list2)))



#pop()
# person={"name":"abc","age":23,"place":"calicut","name":"xyz"}
# print(person.pop("place"))  #remove and return
# print(person.popitem())      #remove and return
# print(person)
# #del
# del person['name']
# print(person)

# set-mutable,unordered,iterable,duplicates not allowed,immutable datatypes as elememts
#set()  - empty set
# set1={"a","b",10,20,30,40}
# print(type(set1))
# print(set1)
# for i in set1:
#     print(i)

#add(),update()
# set1.add("python")
# set1.update([1,2,3])
# set1.update("python")
# set1.update(["python"])
# print(set1)

#remove(),discard(),del
# set1.remove("a")
# # set1.remove("x")
# set1.discard("b")
# set1.discard("x")
# del set1
# print(set1)

# list1=[1,2,1,3,4,1,2]
# list=set(list1)
# print(list)

# list1=[1,2,1,3,4,1,2]
# result=[]
# for i in list1:
#     if i not in result:
#         result.append(i)
# print(result)

# union(),difference()
# set1={1,2,3,4,5}
# set2={3,4,5,6,7}
# print(set1.union(set2))     # 1,2,3,4,5,6,7
# print(set1.intersection(set2)) #3,4,5
# print(set1.difference(set2))   #1,2
# print(set2.difference(set1))   #6,7
# print(set2.symmetric_difference(set1)) #1,2,6,7



#to count vowels in a string
# s="python"
# count=0
# vowels="a","e","i","o","u"
# for i in s:
#      if i in vowels:
#       count+=1
# print(count)

# s="python"
# count=0
# for i in s:
#    if(i=="a")or(i=="e")or(i=="i")or(i=="o")or(i=="u"):
#       count+=1
# print(count)  
# 
# 
# armstrong  number
# num=int(input("enter a no:"))
# sum=0
# temp=num
# while(num>0):
#       rem=num%10
#       sum+=rem**3
#       num//=10
# print(sum)
# if sum==temp:
#       print( "armstrong number")
# else:
#       print("not armstrong number")    


#fibonocci series
# n=int(input("enter the number of series:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ,")
#     a,b=b,a+b


#prime number 10-100
# a=int(input("enter the lower limit:"))
# b=int(input("enter the upper limit:"))
# for i in range(a,b+1):
#     prime=True
#     for j in range(2,i):
#         if i%j==0:
#            prime=False
#            break
#     if prime:
#         print(i)      

#number=10
# guess the number

# number=10
# n=int(input("enter the number:"))
# while n!=number:
#  if n<number:
#     print("n is smaller than number")
#     n=int(input("enter the number"))
#  else: 
     
#       print("n is greater than number")  
#       n=int(input("enter the number"))        
 
# print(f"correct {n}")

# number=10
# while True:
#     n=int(input("enter the number:"))
    # if n>number:
    #     print("greater")
    # elif n<number:
    #     print("smaller")
    # else:
    #     print("correct")
    #     break



        
 
     
   

