# Q1 -Uses a for loop  to print numbers from 1 to 20
# - Skip Numbers  divisible by 4  using the continue statement
# for i in range(1,21):
#     if i%4==0:
#         continue
#     print(i)


# Q2  Implement a program  using a while loop  to - Print 1 to 10
#  Stop the loop  using the break statement 
# i=1
# while(i<=10):
#     if i==7:
#         break
#     print(i)
#     i+=1

#  Q3(1. METHOD) Create a program that Itrates Over a string  "PYTHON" uses a  using countinue statement skip vowels and print only consonants
# name="PYTHON"
# for s in name:
#     if s=='A' or s=='E' or s=='I' or s=='O' or s=='U':
#         continue
#     print(s)

#  Q3(2 METHOD)
# nm='PYTHON'
# for s in nm:
#     if s in 'AEIOU':
#         continue
#     print(s)


# Q4(1 method) Multiplication table using nested loop
# no=int(input("Enter Number:"))
# n=5
# for n in range(1,no+1):
#     for i in range(1,11):
#         print(f'{n} * {i} = {n*i}')

# Q4(2 method) Multiplication table using nested loop
# no=int(input("Enter Number:"))
# n=10
# for i in range(1,n+1):
#     print(f'{no}*{i}={no*i}')

# Q5
# 1
# 12
# 123
# 1234
# 12345

# for i in range(1,6):
#     n=" "
#     for j in range(1,i+1):
#         n=n+str(j)
#     print(n)

# Q6
# 5
# 54
# 543
# 5432
# 54321

# for i in range(5,0,-1):
#     n=" "
#     for j in range(5,i-1,-1):
#         n=n+str(j)
#     print(n)

# Q7
# 5
# 45
# 345
# 2345
# 12345

# for i in range(5,0,-1):
#     n=" "
#     for j in range(i,6):
#         n=n+str(j)
#     print(n)

# Q8
# 12345
# 2345
# 345
# 45
# 5


# for i in range(1,6):
#     n=' '
#     for j in range(i,6):
#         n=n+str(j)
#     print(n)