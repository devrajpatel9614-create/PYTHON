#DATA STRUCTURE-MULTIPLE VALUE STORE
#INBUILD DATA STURTURE-LIST,SET, DICTIONARY,TUPLE
#

#LIST-[]

# a=[1,2,3,4]
# print(type(a))

#heterogeneous nature- you can store multiple data type at the same time

# l=[1,"devraj",True,print()]

#ordered data structure-you can accesss vlaues using indexing cause your data structure is ordered

# a=[10,23,34,5,5]
# print(a[2])

#mutable natuare - you can change any element inside your data structure
#duplicate allows
# l=[1,23,34,4,5,55,]
# l[2]=30
# print(l)

#methods

# a=[12,23,232,21,2,1,1,1,1]
# # a.append(30)
# b=a.pop()
# b=help(list)
#a.clear()
# a.extend()multiple value append kar sakta hai list mein
#a.reverse()
#a.count(12) any value kitne time hai 
# #
# b=a.index(2)
# print(b)


# a=[1,45,5,6,7,7,,6,7,]
# b=a#this is called reference 
# b[0]=444
# print(a)
# # b=a.copy()
# b=a.index()
# a.insert(2,30)

# b=a.pop()
# b=a.copy()
#a.remove(10)


# a=[12,3,4,555,66,7,78,8,88,]
# a.sort()
# a.sort(reverse=True)
# print(a)

# HOW TO CREATE A LIST

# s=int(input("how many elements you want:-"))
# l=[]
# for i in range(s):
#     z=int(input("tell your elements:-"))
#     l.append(z)

# print(l)



# a=[1,2,3,4]
# # for i in range(a):#ONLY ACCESS VALUES
# #     print(a)




# for i in range(len(a)):
#     print(a[i])   #ACCESS BOTH INDEX AND VALUES
      #print(f"{i},{a[i]}")


#print the sum of all the elements
# a=[10,20,30,40,50]
# sum=0
# for i in a:
#     sum=sum+i
#     print(i)
#     sum+=a[i]
# print(sum)




# a=[1,2,3,4,5]
# odd=0
# even=0
# for i in a:
#     if i%2==0:
#         even=even+i
#     else:
#         odd=odd+i    

# print(f"your even sum is{}")

# Write a program to print numbers from 1 to 10 using a for loop.
# for i in range(11):
#     print(i)
# #    Write a program to print all even numbers between 1 and 50 using a for loo

# for  i in range(51):
#     if i%2==0:
#         print(i)

#find max value in this list
# max=0
# l=[1,97,57,4,3456,7654,5678874,7898765,9098765]
# for i in l:
#      if max<i:
#           max=i
# print(max)

# l=[1,23,42,53,53,53]
# # max=l[0]
# index=0
# for i in range(1,len(l)):
#      if max<l[i]:
#           max=l[i]
#           index=i

# print(f"The maximum nummber is {max} and it's index is {index}")

# l=[1,23,42,53,53,53]
# min=l[0]k



# i=0
# # for i in range (1,34):
# #     print(i)
# #     i+=1

# #practice question of list


# l=[2,3,15,15,3,2]
# # l[::-1]
# # print(l)
# rev=[]
# for i in range(len(l),-1,-1):
#     rev.append(l[i])
# print(rev)

# if l==rev:
#     print("pallindrome")
# else:
#     print("not pallindrome")


#SHORTING

# BUBBLE SORT

# l=[2,234,2,2,12,3,4,55,6]
# for j in range(len(l)):# to sort all the elements
#     for i in range(len(l)-1):
#         if l[i]>l[i+1]:
#             l[i],l[i+1] =l[i+1],l[i]

# print(l)


# tuples are:
# ordered
# immutable
# allows duplicate
# # t = ()  this is an empty tuple
# t = (1,2,3,4,4)
# # print(t[0])
# # t[1] = 5    can't assign shows a error
# # print(t)

# # two types of method
# print(t.count(4))
# print(t.index(4))

# #remove duplicate 
# nums = [1, 2, 2, 3, 4, 4, 5]
# print(list(set(nums)))



# # remove dupllicate without using set 



# l=[]
# for i in nums:
#     if i not in l:
#         l.append(i)
# print(l)


# Find the largest element

# Reverse a list

# # Count frequency of elements

# # Difference between a
# l=[1999,2,34,53,2]
# max=0
# for i in l:
#     if i>max:
#         max=i
# print(max)
   



# Reverse a list
# l = [1, 2, 1, 2, 24, 5, 3]
# rev = []

# for i in range(len(l) - 1, -1, -1):
#     rev.append(l[i])

# print(rev)

#count frequency of element
# l=[1,23,1,2,1,2,1,2]
# d = {}

# for i in l:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# print(d)

#count frequency of every element in list
# l=[1,2,23,1,1,22,2,1,2,1,1,1,]
# d={}
# for i in l:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)

# a="devraj"
# s=" "
# for i in range(len(a)):
#     s+=a[i]
# print(s)

# ANAGRAMS-SAME CHARACTER OF FREQUENCY

# a="aabb"
# b="abba"
# if len(a)!=len(b):
#     print("not anagrams")
# elif   sorted(a)==sorted(b):
#     print("anagrmas")
# else:
#     print("not anagrams")
         

# #extract only the even index characters form a string

# a="devraj"
# s=""
# print(a[::2])

# for i in range(len(a)):
#     if i%2 ==0:
#         a+=a[i]
# print(a)


# for i in range(0,len(a),2):
#     s+=a[i]
# print(a)


#remove duplicate characters from a string

a="devraj"
d={}
for i in a:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(d)

s=" "
for i in d:
    if d[i]==1:
        s+=i
print(s)
     



a="devraj"
b="" 
for i in a:
    if i not in b:
        b+=i
print(b)




l=[12345654322]



# l=[2,3,15,15,3,2]
# # l[::-1]
# # print(l)
# rev=[]
# for i in range(len(l),-1,-1):
#     rev.append(l[i])
# print(rev)

# if l==rev:
#     print("pallindrome")
# else:
#     print("not palindrome")

