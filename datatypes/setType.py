# crud operations in set
s={1,2,3,4}
print(s)

# Using set() function
s1=set([3,4,5,6])
print(s1)

# Read
print(1 in s)
print(5 in s)

# Itrate through the set
for item in s:
    print(item)


# update using add() method
s={1,2,3,4}
s.add(5)
print(s)

# update using update() method
s.update([6,7])
print(s)

# attempting to add duplicate element
s.add(3)
print(s)


# delete
my_set={1,2,3,4,5}
my_set.remove(3)
print(my_set)

# delete non-existing element
# my_set.remove(10)   raise key error
print(my_set)

# removes specified element from the set
my_set.discard(2)
print(my_set)

# attempting to discard non-existing element
my_set.discard(15)
print(my_set)

# Remove and return an arbitrary element
rm_ele=my_set.pop()
print(rm_ele)
print(my_set)

# Attempting to pop from an empty set
e_Set=set()
# e_Set.pop()  # raise keyError
print(e_Set)

my_set.clear() #clear set
print(my_set)


# methods of set
# add()
my_set={1,2,3}
my_set.add(4)
print(my_set)

# remove()
my_set.remove(2)
print(my_set)

# discard()
my_set.discard(1)
print(my_set)

# Pop()
my_set.pop()
print(my_set)

# clear()
my_set.clear()
print(my_set)

# union()
s1={1,2,3,4}
s2={3,4,5,6,7}
res=s1.union(s2)
print(res)

# update()
s1.update(s2)
print(s1)
s2.update(s1)
print(s2)

# intersection
s1={1,2,3,4}
s2={3,4,5,6,7}
res=s1.intersection(s2)
print(res)

# intersection_update()
s1={1,2,3,4}
s2={3,4,5,6,7}
s1.intersection_update(s2)
print(s1)

# difference
s1={1,2,3,4}
s2={3,4,5,6,7}
res=s1.difference(s2)
print(res)
res1=s2.difference(s1)
print(res1)