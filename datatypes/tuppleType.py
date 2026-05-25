# 1. create tupple
t=(1,2,3,"hello",4.5)
print(t)
# you can create single element tupple using comma
single_tuple=(5,)
print(single_tuple)

# 2 REad or Access
# -indexing
f_ele=t[0]
s_ele=t[3]
print(f_ele)
print(s_ele)

# -slicing

subset=t[1:4]
print(subset)

# 3. Update->Tuples are immutable which means you cannot change their elements
# t[0]=10
print(t)

# immutability
# t[1]="World"

# 4. delete
# cannot delete indivisul elements from tuple
# del t
# print(t) #raise Named Error

# methods of tuple
# Count()
t=(1,2,3,4,1,1)
c=t.count(1)
print(c)

# index()
t=('apple','banana','cherry')
i_banana=t.index('banana')
print(i_banana)



