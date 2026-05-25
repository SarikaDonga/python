#--------Que:1 Write a program to demonstrate different formatting options in print():
# 1.Use sep to separate values with a custom character.
# 2.Use end to customize what appears at the end of a print() statement.

print("Apple","Banana","Mango",sep='/')
print("Apple","Banana","Mango",sep='-')

print("Hello",end=' ')
print("World",end='*')

print("Welcome to",end=' -> ')
print("World")

print("A","B","C",sep='*', end=' END\n')
print("Hello")


# --------Que:2 Create a program that asks the user for their name, age, and favourite hobby using the input() function, then displays a formatted message like:

# "Hello, <name>! At <age>, enjoying <hobby> sounds fun!"
# name=input("Enter Name:");
# age=input("Enter Age:");
# hobby=input("Enter Hobby:")

# print("Hello "+name+"! At "+ age+ "enjoying "+hobby+ "sounds fun" )
# print(f'Hello {name} ! At {age} enjoying {hobby} sounds fun')

#----------- Q.3 Perform addition, subtraction, multiplication, division, floor division, modulus, and exponentiation on two numbers input by the user.

# a=int(input("Enter Value of A:"))
# b=int(input("Enter Value of B:"))
# print(f"Addition is:{a+b}")
# print(f"Substraction is:{a-b}")
# print(f"Multiplication is:{a*b}")
# print(f"Division is:{a/b}")
# print(f"Modulo is:{a%b}")





#------ Q.4 Declares variables of different datatypes (integer, float, string, boolean, complex, etc.). Prints their values and types using the type() function.

a=10
b=5.3
name="Sarika Donga"
c=True
d=5+2j
print(f"Value of A:{a} and type:{type(a)}")
print(f"Value of B:{b} and type:{type(b)}")
print(f"Value of C:{c} and type:{type(c)}")
print(f"Value of D:{d} and type:{type(d)}")
print(f"Name:{name} and type:{type(name)}" )


#Create a program where the user inputs their height and weight.

height=152
weight=58
print(f"Height is:{height} and Weight:{weight}")

# Implement a program to demonstrate logical operators (and, or, not) by asking the user for boolean inputs (e.g., true/false values).

a=input("Enter Value of A:(True/False):")
b=input("Enter Value of B:(True/False):")

a=a.lower()=="true"
b=b.lower()=="true"

# Logical Operator
print("AND (a and b)",a and b)
print("AND (a or b)",a or b)
print("AND (not a)",not a)
print("AND (not b)",not b)

x=10
print(x)

# Write a program to demostrate assignment operators (=,+=,-=,*=,/=) using a single variable.
a=10
a+=5
print("Value of A:",a) //15
a-=2;
print("Value of A:",a)
a*=2
print("Value of A:",a)
a/=2
print("Value of A:",a)