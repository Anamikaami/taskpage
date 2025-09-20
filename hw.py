# numbers=[0,10,20,90,11,77,30,40,50]
# result=0
# for i in numbers:
#     if i>=result:
#         result=i #result=10
# print(f"{result} is largest")


# n=int(input("enter the number"))
# rev=0
# for i in range:
#     if n>0:
#         rev=n%10
        

# # palindrome number
# n=(input("enter the number:"))
# pal=n
# rev=0
# while(n>0):
#     temp=n%10
#     rev=rev*10+temp
#     n=n//10
    
# if rev==pal:
#        print("palindrome")
# else:
#         print("not palindrome")


#count the number of digits
# num=int(input("enter the number:"))
# count=0
# while num>0:
#     num//=10  
#     count+=1
# print(count)


#prime or not
# n=int(input("enter the number:"))
# prime=True
# not_prime=0
# for i in range(2,n):
#         if n%i==0:
#          prime=False
#          break
# if prime:
#        print("prime")

# else:
#        print("not prime")

      
# li=[1,2,3,4,5]
# # result=[(i,i**2) for i in li ]
# # print(result)

# result=[(i,i**2) if i%2==0  else   (i,i**3)  for i in li ]
# print(result)


# item=input("enter the item:")
# price=int(input("enter the price:"))
# ovnyt=int(input("overnight delivery:"))
# shipping=0
# invoice=0
# if ovnyt==0 :
#     invoice=price
# else:
#     ovnyt==1
#     invoice=price+5

# if price<=10:
#     shipping=invoice+2
# else:
#     shipping=invoice+3

# print(f"invoice={shipping}")
     
  #dict aaytt count of each element 
# numbers=[10,20,30,10,40,30,50]
# dict1={}
# for i in numbers:
#     if i not in dict1:
#         dict1[i]=1
#     else:
#         dict1[i]+=1
# print(dict1)

#converting list into dictionary
# list1=['one','two','three']
# list2=[1,2,3]
# dict={}
# for i in range(len(list1)):
#     dict.update({list1[i]:list2[i]})
# print(dict) 

# # to remove duplicates in list
# list1=[1,2,1,3,4,1,2,3,5]
# set1=set(list1)
# print(list(set1))

# to count vowels in a string
# s="python"
# count=0
# vowels="aeiouAEIOU"
# for i in s:
#     if i in vowels:
#         count+=1
# print(count)

#armstrong number
# num=int(input("enter the number:"))
# sum=0
# temp=num
# while(num>0):
#     rem=num%10   #rem=3
#     sum+=rem**3 
#     num//=10  
# if sum==temp:
#     print("armstrong number")
# else :
#     print("not armstrong number")


#fibonacci series
# n=int(input("enter the series limit:"))
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     a,b=b,a+b

# n=int(input("enter the series limit:"))
# a=0
# b=1
# while a<=n:
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c





#Bank 
# class Bank:
#     current_balance=10000
#     def __init__(self,name,account_no):
#         self.name=name
#         self.account_no=account_no
        
    
#     def personal_info(self):
#         print(f"Name:{self.name}\nAccount_no:{self.account_no}\nCurrent_balance:{self.current_balance}")

#     def deposit(self,amount):
#         self.current_balance=self.current_balance+amount
#         print(f"Account has credited {amount}\ncurrent_balance={self.current_balance}")
#     def withdraw(self,withdrawamt):
#         if self.current_balance>=withdrawamt:
#           self.current_balance=self.current_balance-withdrawamt
#           print(f"Account has debited {withdrawamt}\nCurrent_balance{self.current_balance}")
#         else:
#             print("insufficient balance")
# account=Bank("Anamika",172478597489)
# account.personal_info()
# account.deposit(1000)
# account.withdraw(5000)






# n=int(input("enter the age:"))
# if n>=18:
#     print(f"{n} can vote")
# else:
#     print(f"{n} cannot vote")



# n=int(input("enter the no:"))
# if n%2==0 :
#     if n%5==0:
#       print(f"{n} is divisible by 2 and 5")
#     else:
#        print(f"{n} is divisible by 2 not by 5")
# elif n%5==0:
#      print(f"{n} is divisible by 5 not by 2")   

# else:
#     print(f"{n} is not divisible by both 2 and 5")




# for row in range(5):
#     for col in range(row+1):
#         print("*",end=" ")
#     print()

# n=5
# for row in range(n):
#     for col in range(n-row):
#         print(" ",end=" ")
#     for col in range(row+1):
#         print("*",end=" ")
#     print()


# n=5
# for row in range(n):
#     for col in range(row):
#         print(" ",end=" ")
#     for col in range(n-row):
#         print("*",end=" ")
#     print()


# for row in range(5):
#     for col in range(row+1):
#         print(col+1,end=" ")
#     print()


#square
# for row in range(5):
#     for col in range(5):
#         if row==0 or row==4 or col==0 or col==4:
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()



# # print O
# for row in range(5):
#     for col in range(5):
#         if( row==0 or row==4) and (col!=0 and col!=4) or (col==0 or col==4) and (row!=0 and row!=4):
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()


# #print D
# for row in range(5):
#     for col in range(5):
#         if (row==0 or row==4) and col!=4 or (col==0 or col==4) and row!=4 and row!=0:
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()


#print A
# for row in range(5):
#     for col in range(5):
#         if (row==0 and col!=0 and col!=4 ) or ((col==0 or col==4) and row!=0) or row==2:
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()


#print C
# for row in range(5):
#     for col in range(5):
#         if (row==0 or row==4) and (col!=0 and col!=4) or col==0 and row!=0 and row!=4:
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()


#print L
# for row in range(5):
#     for col in range(5):
#         if col==0 or row==4:
#              print("*",end=" ")
#         else:
#              print(" ",end=" ")
#     print()

#
# s="python programming"
# first=s[0]
# s2=s.replace(first,"*")
# print(first+s2[1:])


# s="abc@123" to print the count of alphabbets,numbers,space,special characters
# s="abc@123"
# alpha=0
# num=0
# space=0
# spcl=0
# for i in s:
#     if (i.isalpha()):
#         alpha+=1
#     elif(i.isnumeric()):
#         num+=1
#     elif (i.isspace()):
#         space+=1
#     else:
#         spcl+=1
# print(f"alpha={alpha}")
# print(f"numeric={num}")
# print(f"space={space}")
# print(f"special={spcl}")



# s="eat",result="eating" if length of s>=3
# s="eating",results="eatingly" if length of s>=3
# s="at",results="at" if length of s<3

# num=0
# for row in range(5):
#     for col in range(row+1):
#         print(num+1,end=" ")
#         num+=1
#     print()
    

# n="1234567890"
# s=(n[0:4])
# print(s.ljust(10,"*"))


#largest frm list
# li=[100,200,300,400]
# max=0
# for i in li:
#     if i>max:
#         max=i
# print(f"largest={max}")
    
        

#rev of no
# n=int(input("enter the no:")) #153
# rev=0
# while n>0:
#     temp=n%10  #temp=15
#     rev=rev*10+temp #rev=15
#     n=n//10  
# print(f"rev of a number is{rev}")
    


#palindrome
# n=int(input("enter the number:"))
# temp=n
# rev=0
# while n>0:
#     rem=n%10
#     rev=rev*10+rem
#     n//=10
# print(rev)
# if rev==temp:
#     print("palindrome")
# else:
#     print("not palindrome")


#string pal
# s=(input("enter the string:"))
# s2=(s[::-1])
# if s==s2:
#     print("palindrome")
# else:
#     print("not palindrome")


#count no of digits
# n=int(input("enter the no of digits:"))
# count=0
# while n>0:
#     n=n//10 
#     count+=1
# print(f"count={count}")


#prime no or not
# n=int(input("enter the number:"))
# prime=True
# not_prime=0
# for i in range(2,n):
#     if n%i==0:
#         prime=False
#         break
# if prime:
#     print("prime")
# else:
#     print("not prime")

#dict count
# numbers=[10,20,30,10,40,50,30]
# dict={}
# for i in numbers:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1
# print(dict)



# dict={"n1":100,"n2":200,"n3":300,"n4":400}
# sum=0
# for i in dict:
#     sum=sum+dict[i]
# print(sum)


# list1=['one','two','three']
# list2=[1,2,3]
# li={}
# for i in range(len(list1)):
#     li.update({list1[i]:list2[i]})
# print(li)


# to count vowels
# s="python"
# count=0
# vowels="a","e","i","o","u"
# for i in s:
#     if i in vowels:
#         count+=1
# print(count)
    


#armstrong no
# n=int(input("enter the 3 digit number:"))
# sum=0
# temp=n
# while n>0:
#     rem=n%10
#     sum=sum+rem**3
#     n=n//10
# print(sum)
# if sum==temp:
#     print("armstrng no")
# else:
#     print("not armstng")


#fibonacci series
# n=int(input("enter the series limit:"))
# a=0
# b=1
# while a<=n:
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c
    

#10-100 prime
# a=int(input("enter the lower limit:"))
# b=int(input("enter the upper limit:"))
# for i in range(a,b+1):
#          prime=True
#          for j in range(2,i):
#             if i%j==0:
#                   prime=False
#                   break
#          if prime:
#                print(i)



#guess the no
# num=10
# n=int(input("enter the  number:"))
# while n!=num:
#     if n<num:
#         print(f"number is smaller")
#         n=int(input("enter the  number:"))
#     else:
#         print(f"number is greater")
#         n=int(input("enter the  number:"))
# print("correct")


#H
# for row in range(5):
#     for col in range(5):
#         if (col==0 or col==4)  or row==2:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# n=(1,2,3,4,5,6,7,8,9)
# even=0
# odd=0
# for i in n:
#     if i%2==0:
#         even+=1
#     else:
#         odd+=1
# print(even)
# print(odd)

# input="malayalam"
# temp=input
# s=(input[::-1])
# if s==temp:
#     print("palindrome")
# else:
#     print("not pal")




# n=int(input("enter the  number:"))
# a=0
# b=1
# while a<=n:
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c

# n=int(input("enter the  number:"))
# prime=True
# not_prime=0
# for i in range(2,n):
#     if n%i==0:
#         prime=False
#         break
# if prime:
#     print("prime")
# else:
#     print("not prime")
    


# for row in range(5):
#     for col in range(5):
#         if (col==0 or col==4) and (row!=0  ) or row==0 and (col!=0 and col!=4) or row==2:
#             print("*",end=" ")

#         else:
#             print(" ",end=" ")
#     print()


# for row in range(5):
#     for col in range(5-row):
#         print(col+1,end=" ")
#     print()

#factorial of a number
# n=int(input("enter the  number:"))
# fact=1
# for i in range(1,n+1):
#     if n!=0:
#         fact=fact*i 
# print(fact) 

#using recursion
# n=int(input("enter the  number:"))
# def find_factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*find_factorial(n-1)
# print(find_factorial(n))


# list=[4,3,1,3,2,3,4,5]
# result=set(list)
# print(result)

# list=[4,3,10,3,2,30,40,50]
# smallest=list[0]
# for i in list:
#     if i<smallest:
#         smallest=i
# print(smallest)


# li=[1,2,3]
# result=[(i,i**2) for i in li]
# print(result)

# list1=[1,2,4,6]
# list2=[1,2,4,6,5,7,8,9]
# result=list(set(list1) | set(list2))
# print(result)



# #print D
# for row in range(5):
#     for col in range(5):
#         if(row==0 or row==4) and col!=4 or (
           
           
           
#          col==4 and row!=0 and row!=4) or col==0:
#          print("*",end=" ")
#         else:
#            print("*",end=" ")
#     print()


