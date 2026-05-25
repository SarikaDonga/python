






# Using % Operator
name="sarika"
age=29
str="Name is %s and Age is %d."% (name,age)   
print(str)

# Using str.format() method
str1="My name is {} and I am {} years old.".format(name,age)
print(str1)

# using Indexing
str2="My name is {0} and I am {1} years old.".format(name,age)
print(str2)

# Using name Placeholder
str3="My name is {name} and I am {age} year old.".format(name=name,age=age)
print(str3)

str4=f"My name is {name} and I am {age} years old."
print(str4)


# center
s="hello"
centered=s.center(11)
centered1=s.center(11,"*")
print(centered)
print(f"'{centered}'")
print(f"'{centered}'")
print(f"'{centered1}'")

centered2=s.center(3)
print(centered2)

# using center() string formatting
header="Name"
value="Sarika"
formatted=f"{header.center(10)} | {value.center(10)}"
print(formatted)


# string Operations
# concatenation
str1="Hello"
str2="World"
combined=str1+ " "+str2
print(combined)

# Repeatation
repeated="Ha"*3
print(repeated)

# indexing
text="Python"
first_char=text[0]
last_char=text[-1]
print(first_char)
print(last_char)

# slicing
substring=text[1:4]
print(substring)

# length
length=len(text)
print(length)


# string methods
text="hello World"
print(text.lower())

print(text.upper())
print(text.capitalize())
print(text.title())
print(text.capitalize())

text1=" Hello World "
print(text1.strip())
print(text1.split())

li=["Hello","World"]
print(' '.join(li))


print(text1.find("World"))

print(text.replace("World","Python"))