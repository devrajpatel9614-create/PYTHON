#FUNCTION 

#USER  difined function

# def greeting():#defining a function
#     print("hello dev")#calling function

# greeting()
# greeting()


#parameters and arguments

# def addition (a,b):a,b  defining a function is parameter 
#     print(a+b)

# addition(20,30)-calling a function is argument
# addition(2,3)
# addition(20,3)
# addition(2,0)

# addition(20,34567)
# addition(2,234565432345543)

# def count(n):
#     if n==12:
#         return
#     print(n)
#     count(n+1)

# count(1)


# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     hello5()
#     print("hello4")

# def hello5():
#     print("hello5")
#hello1()


# def palindrome(n):
#     rev=0
#     copy=n
#     while n>0:
#         rev=rev*10+n%10
#         n=n//10

        


# def primechecker(a):
#     for i in range (2,a):
#         if a%i==0:
#             return "not a prime"
#     return "prime number" 



# print(primechecker(19))
# print(primechecker(39))
# print(primechecker(12))
# print(primechecker(11))
# print(primechecker(134567))





#class 18th

# type of  parameters and aarguments 


# def  hello(a,b,c):
#     print(a+b+c)


# hello(12,c=15,b=13)#arguments

#you can define the parameters before
#providing the values and they are lnown
#as keywords arguments:
#you cannot provides positonal arguments
#after a keywords arguments



# def regestration(paisa,name,number="none"):
#     print(paisa)
#     print(name)
#     print(number)



# regestration(50000,"rahul",987654321)

#we can give default values to our parameter and we cannot create a normal parameter after 
#default paramter

# import random
# original = random.randint(1,100)
# tries = 0
# while True:
#     tries = tries+1
#     print(f"try - {tries}")
#     guess = int(input("guess a number"))



#     if original==guess:
#         print("you won the game in{tries}:-")
#         break

#     elif guess<original:
#         print("go a bit higher!")
#     elif guess>original:
#         print("go bit lower")


#1-rock
#2-paper
#3-scissors
# import random 

# comp_score = 0
# human_score = 0 

# while True:
#     if human_score == 5:
#         print("you won the game congratulations ")
#         break
#     if comp_score == 5:
#         print("computer won the game ")
#         break

#     you = int(input("press 1 - for rock , press 2 for paper and press 3 for scissors :- "))
#     if you >3 or you < 1:
#         print("wrong input choose again ")
#         continue
#     comp = random.randint(1,3)

#     if you == 1 and comp == 3:
#         human_score += 1 
#         print(f"you won this round \ncurrent score - you - {human_score} and comp - {comp_score}")

#     elif you == 2 and comp == 1:
#         human_score += 1 
#         print(f"you won this round \ncurrent score - you - {human_score} and comp - {comp_score}")    

#     elif you == 3 and comp == 2:
#         human_score += 1 
#         print(f"you won this round \ncurrent score - you - {human_score} and comp - {comp_score}")
        
#     elif you == comp:
#         print("its a draw")
#         print(f"it was a draw\ncurrent score - you - {human_score} and comp - {comp_score}")

#     else:
#         comp_score = comp_score + 1 
#         print(f"comp won this round\ncurrent score - you - {human_score} and comp - {comp_score}")


# # # *args function    only "*" is important args not -the output is always come in tuple-
# def add(a, b, *chacha):
#     print(a, b, chacha)

# # Correct usage
# add(2, 2, *[1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 0])

# def add(*a):
#     return sum(a)
# print(add(1,1))
# #**kwargs function - form for diictonary

# def info(**modiji):
#     print(modiji["name"])
#     print(modiji["age"])
# def info(**modiji):
#     for key,value in modiji.items():
#         print(key,value)
        
    
# info(name = "Rahul",age=23 , gender = "gay")    

# def demo(*args,**kwargs):
#     print(f'args: {args}')
# #     print(f'kwargs:{kwargs}')
# demo(1,2,3,name,=dev,city='bhopal')

# args-sirf values matter karti hai
# # kwargs-parameter with values matter karti hai

# l=[3,2,3,2,2,2]
# d={}
# for i in l:
#     if i not in d:
#         d[i]=1
#     else:
#         d[i]+=1
# for j in d.values():
#     if j%2!=0:
#         return False
# return True


#LAMBDA FUNCTION THIS FUNCTION IS IMP

#SYNTEX:
#lambda PARAMETER: CODE TO BE EXECUTED FI PARAMETER ARE THERE
#LAMBDA->KEYWORD
#lambda


#ADDS UP 2 NUMBER
# def add(a,b):
#     print(a+b)
# add(1,2)

# sample=lambda a,b:a+b
# print(sample(1,2))



# #question
# sample = lambda a: "even"if a%2==0 else "odd"
# print(sample(3))

#POSITIONAL PARAMETER
# dev=lambda l,i: l[i].
# print(dev([1,2,34,5,56,7,],3))

#DEFAULT PATAMETER-function define
# dev=lambda l,i=2: l[i]
# print(dev([1,2,34,5,56,7,],3))

#KEYWORD ARGUMENTS-funntion define(patameters)

# def dev(name,age,gender):
#     print(name,age,gender)
# dev(name="dev,age=34,gender=not")

# sample=lambda name,gender:print(name,gender)
# sample(name="dev",gender="male")


# l=[1,34,5,6543,32,3]
# sum=0
# for i in l:
#     sum+=i
# avg=sum/len(l)

# print(avg)

# print()
# print("")

# l=[1,2,3,4]
# print(type(l))








