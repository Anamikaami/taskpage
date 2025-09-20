#open(),write(),read(),close(),rename(),remove()
# mode-"r","w","a","x","rb","ra","rw","wr"
# f=open("file1.txt","r")
# f=open("file1.txt")
# print(type(f.read()))
# print(f.read())
# print(f.readline())
# print(f.readline())

# f.seek(3)
# print(f.tell())
# print(f.readlines())
# print(f.tell())


# for i in f:
#     print(i)

# f=open("file.txt","w")
# # f.write("hello\n")
# # f.write("welcome\n")
# # f.write("bye")
# f.writelines(["hello\n","welcome\n","bye"])
# f.close

#to find the number of lines in file1.txt
# with open("file1.txt") as f:
#      print(len(f.readlines()))


# To find the count of "i" in file1.txt
# with open("file1.txt") as f:
#     count=0
#     for i in f:
#        if i.startswith("i") or i.startswith("I"):
#         count+=1
#     print(count)

# To count the words in file1.txt
# f=open("file1.txt","r")
# list1=f.read().split()
# print(len(list1))

# with open("file1.txt","a") as f:
#     f.write("\n************")

#remove
# import os
# if os.path.exists("file1.txt"):
#     os.remove("file1.txt")
# else:
#     print("file doesnt exist")

# if os.path.exists("file2.txt"):
#     os.rename("file2.txt","newfile.txt")


# import random
# print(random.random())
# print(random.randint(1000,9999))
# list1=[10,50,30,100,200]
# print(random.choice(list1))
# print(random.choices(list1))
# random.shuffle(list1)
# print(list1)

# import math
# print(math.factorial(10))
# print(math.sqrt(25))
# print(math.cos(0))

# import datetime
# today=datetime.datetime.now()
# print(today)

# from datetime import date
# print(date.today())

# today=datetime.datetime.now()
# print(today.strftime("%a")) #day wed
# print(today.strftime("%A")) #wednesday
# print(today.strftime("%b")) #Aug
# print(today.strftime("%B")) #August
# print(today.strftime("%d")) #13
# print(today.strftime("%m")) #08
# print(today.strftime("%y")) #25
# print(today.strftime("%Y")) #2025
# print(today.strftime("%H")) #hour
# print(today.strftime("%M")) #minutes
# print(today.strftime("%S")) #seconds

