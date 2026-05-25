# Q1 Format String
# fname=input("Enter FirstName:")
# lname=input("Enter LatName:")
# print('Hello {} ,{}'.format(fname,lname))

# Q2 Format String
# items=input("Enter Items Name:")
# price=float(input("Enter Price:"))
# print(f"Item {items} and its Price {price}")

# Q3 Reverse String
# s=input("Enter String:")
# if s==s[::-1]:
#     print("Palindrom")
# else:
#     print("Not Plaindrom")

# Q3 Reverse String
# s=input("Enter String:") #nayan
# is_palindrom=True
# for i in range(len(s)//2):  #5/2=2.5,2
#     if s[i]!=s[-i-1]:    #s[0] !=s[-0-1]   , 0,-1 n!=n
#         is_palindrom=False
#         break
# if is_palindrom:
#     print("Palindrom")
# else:
#     print("Not Palindrom")

# s = input("Enter a string: ")  #Sarika
# s = s.lower().replace(" ", "")    #

# if s == s[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

# Q5
sentance="Machine Learning and AI are trending"
print(sentance.replace("AI","Artificial Intelligence"))

sentance1="data data mining and big data"
print(sentance1.count("data"))

# Q6
fruits="apple banana grapes"
print(fruits.split())

language=["Python","is","awesome"]
print(" ".join(language))


text="""line1
line2
line3"""
lines=text.splitlines()
for line in lines:
    print(line)

# Q7 start and endwith string
text="hello amazing world welcome"
if text.startswith("hello") and text.endswith("world"):
    print("Matched")
else:
    print("Not Matched")

# Remove non-alphanumeric character
import re
text="Data123#Science"
result=re.sub(r'[^a-zA-Z]','',text)
print(result)

# reverse the string
text="Python"
rev=text[::-1]
print(rev)