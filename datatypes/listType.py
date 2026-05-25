# 1. -----------createlist

# using square[] brackets
my_list=[1,2,3,4,5]
my_list1=[1,2,3,'hello',3.14,True]
print(my_list)
print(my_list1)

# Using list constructur
mylist=list((1,2,3,4,5))
print(mylist)

# Empty list
mylist=[]

# 2.----------- Read and access
# -indexing
first=my_list[0]
print(first)
last=my_list[-1]
print(last)
# -slicing
sub_list=my_list[1:4]
print(sub_list)

# - iteration
for item in my_list:
    print(item)

# 3.----- Update
# changing an element
my_list[2]=10
print(my_list)

# Adding element add element on last of the list
my_list.append(6)
print(my_list)

# add using index using insert() method
my_list.insert(3,100)
print(my_list)

#4. ------Delete
# -del keyword at index
del my_list[2]
print(my_list)
# delete the entire list
del my_list1
# print(my_list1)

# - using remove()
my_list=['apple','banana','cherry','banana']
print(my_list)
my_list.remove('banana')
print(my_list)

# -using pop()
my_list=[1,2,3,4,5]
last_ele=my_list.pop()
print(last_ele)
print(my_list)

# second element
second_ele=my_list.pop(2)
print(second_ele)
print(my_list)


#-------- methods of list

# 1. Append() adds element to the end of the list
my_list=[1,2,3]
my_list.append(4)
print(my_list)

# 2. extend() extends the list by appending elements
my_list=[1,2,3]
my_list.extend([4,5])
print(my_list)

# 3. insert() inserts an element at a specified index
my_list=[1,2,3]
my_list.insert(1,4)
print(my_list)

# 4. index() returns the index of the first occurness value
my_list=[10,20,30,40]
index_of_20=my_list.index(30)
print(index_of_20)

# count()
my_list=[10,20,30,20,50]
count_of_20=my_list.count(20)
print(count_of_20)

# sort()
my_list=[30,10,20]
my_list.sort()
print(my_list)

# reverse()
my_list=[10,20,30]
my_list.reverse()
print(my_list)

# copy
my_list=[10,20,30]
copy_list=my_list.copy()
print(copy_list)

# clear
my_list=[1,2,3,4,5]
my_list.clear()
print(my_list)