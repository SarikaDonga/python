# -------------------------------Q1.-------------------------------------
# no=input("Enter Value:")
# print(no,type(no))
# a=int(no)
# print(a,type(a))

# b=float(no)
# print(b,type(b))

# c=str(a)
# print(c,type(c))

# d=bool(no)
# print(d,type(d))


# # -------------------------- Q2-------------------------------------

# n1=float(input("Enter Value:"))
# print(n1,type(n1))
# n2=int(n1)
# print(n2,type(n2))

# # Q1.
# no=input("Enter Value:")
# print(no,type(no))
# a=int(no)
# print(a,type(a))

# b=float(no)
# print(b,type(b))

# c=str(a)
# print(c,type(c))

# d=bool(no)
# print(d,type(d))


# -------------------------- Q2-------------------------------------

# n1=float(input("Enter Value:"))
# print(n1,type(n1))
# n2=int(n1)
# print(n2,type(n2))

# -------------------------- Q3-------------------------------------

# n=input("Enter Value(True/False)")
# bool_value=n=="True"

# a=int(bool_value)
# b=str(bool_value)

# print(bool_value,type(bool_value))
# print(a,type(a))
# print(b,type(b))



# -------------------------- Q4-------------------------------------

# Q4: Variables of Different Data Types
a=10
b=5.2
c="sarika"
d=True
e=[8,4,5]
f=(9,8,7)
g={"Name":"Sarika"}

data=[a,b,c,e,f,g]
for i in data:
    print(i)
    print(type(i))
    print(id(i))

# -------------------------- Q5-------------------------------------
# Memory Address Comparision
x=100
y=100

print("X id",id(x))
print("Y id",id(y))
print("Same Memory:",id(x)==id(y))
y=200
print("\n After Modifying:")
print("X id",id(x))
print("Y id",id(y))
print("Same Memory:",id(x)==id(y))
