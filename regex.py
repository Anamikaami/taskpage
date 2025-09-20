#regular expressions
#search pattern
#username="abc@123"

#search,findall,finditer,sub,split

# import re
# username=input("enter the username:")
# pattern="abc"
# print(re.search(pattern,username))
# if re.search(pattern,username):
#     print("valid username")
# else:
#     print("invalid username")

#meta characters/quantifiers
#[abc]-returns a match if the string contains a or b or c
#[123]-returns a match if the string contains 1 or 2 or 3
#[0-9]-returns a match if the string contains digits from 0-9
#[a-z]
#[A-Z]
#[a-zA-Z0-9]        alphabets from a-z or digits from 0-9          
#                  -returns a match if the string contains
# #    

#findall
# import re
# username=input("enter the username:")
# pattern=r"\s" #space
# print(re.findall(pattern,username))
# for i in re.finditer(pattern,username):
#     print(i)

# print(re.sub(pattern,"*",username)) #sub substitutes "a" with "*"
# print(re.split(pattern,username))

# print(r"luminar\newfolder\tkinder")  
# print(r"luminar\\newfolder\\tkinder") #both r and \\ are used for escape.

#metacharacters
#a* -zero or more times existing aano
#a+ - one or more occurances
#a?-atmost one
#^a-starts with a 
#a$-ends with a 
#{lower,upper}-[0-9]{2,5}
#[0-9]{10}max
# {5,}-min 5
#a|b -a or b
#a.c -single character abc,axc,asc in btw oru char

# import re
# string="the rain in spain is heavy"
# pattern="in*" 
# print(re.findall(pattern,string))

# import re
# string="the rain inn spain is heavy"
# pattern="in+" 
# print(re.findall(pattern,string))

# import re
# string="the rain inn spain is heavy"
# pattern="in?" 
# print(re.findall(pattern,string))

# import re
# string="the rain inn spain"
# pattern="^t" 
# pattern="^he" 
# print(re.findall(pattern,string))

# import re
# string="the rain inn spain is heavy"
# pattern="heavy$" 
# print(re.findall(pattern,string))

# import re
# phone=input("enter the phone number:")
# pattern="^[6-9][0-9]{9}$"
# if re.search(pattern,phone):
#     print("valid phone number")
# else :
#      print("invalid phone number")


# +91-987854634
# +91 987854634
# 0987854634
# 987854634

# import re
# phone=input("enter the phone number:")
# pattern=r"^((\+91[-\s]?)|0)?[6-9][0-9]{9}$"
# if re.search(pattern,phone):
#     print("valid phone number")
# else :
#      print("invalid phone number")


#username containing atleast one alphabet,one number and one special character
# import re
# password=input("enter the password:")
# pattern=r"^(?=.*[a-z])(?=.*[0-9])(?=.*[!@#$%^&*]).{8,}$"
# if re.search(pattern,password):
#     print("valid password")
# else :
#      print("invalid password")


#Email creating
# abc123@gmail.com
# 123abc@gmail.com
# 123.qwerty@yahoo.com
# qwerty123@edu.in

# import re
# email=input("Enter the email:")
# pattern=r"^(?=. [a-z0-9])[@](gmail)|(yahoo)|(edu)(.com)|(/in)$"
# if re.search(pattern,email):
#     print("valid email")
# else :
#      print("invalid email")



