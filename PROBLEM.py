# while practise

#problem print squares of number from 1 to 10 


# i=1
# while i<=10:
#      print(i*i)
#      i=i+
# print("devraj patel")

#print multiole of 3 up to 30
# i=3
# while i<=30:
#      if i%3==0:
#           print(i)
#      i=i+1

#problem keep asking user to enter a number;stop only when user enter a negative number

# n=int(input("enter the number"))
# while n>=0:
#     print(n)
#     break

#problem take 5 number from user andprint thier total using while loopn


# n=int(input("enter the number"))
# sum=0
# while len(n<6):
#     print(n+sum)
# n = int(input("enter the number"))
# sum = 0
# while n < 6:
#     print(n + sum)
#     n = n + 1   # increment n to avoid infinite loop


# total = 0        # to store the sum
# count = 0        # to count how many numbers entered

# while count < 5:             # loop runs 5 times
#     num = int(input("Enter a number: "))
#     total = total + num      # add the number to total
#     count = count + 1        # increment count

# print("The total is:", total)




#problem print of sum of  even number 1 to 20
# sum=0
# i=0
# while i<=20:
#     if i%3==0:
#         sum=sum+i
#     i=i+1
# print(sum)

# problem ask user to enter number & count how many are positive and negative until user enter 0


# count1=0
# count2=0

# n= int(input("Enter the number:"))

# while n!=0:
#     if n>0:
#         count1+=1
#     elif n<0:
#         count2+=1
    
#     n=int(input("enter the number:"))
# print("positive number" ,count1)
# print("negative number" ,count2)

# count1 = 0  # positive count
# count2 = 0  # negative count

# n = int(input("Enter the number: "))

# while n != 0:
#     if n > 0:
#         count1 += 1      # increment positive count
#     elif n < 0:
#         count2 += 1      # increment negative count

#     n = int(input("Enter the number: "))

# print("Positive numbers:", count1)
# print("Negative numbers:", count2)
    
    

#check  if a number  using while loop
# num = int(input("Enter a number: "))

# i = 3
# is_prime = True

# while i < num:
#     if num % i == 0:
#         is_prime = False
#         break
#     i += 1

# if num > 1 and is_prime:
#     print("Prime")
# else:
#     print("Not prime")


#problem reverse a number using a while loop

# num=1234
# rev=0

# # while num>0:
# #     digits=num%10
# #     rev= rev*10 + digits
# #     num//=10


# # print("Reversed number:",rev)


# #problem write a program that keeps asking username and password until the correct one is entered (max three attempt.)if all attempts fail, print'access denied'


# # correct_username="admin"
# # correct_password="1234"

# # attempt=0
# # max_attempt=3

# # while attempt<max_attempt:
# #     username=input("Enter Username")
# #     password=input("Enter Password")

# #     if username==correct_username and password==correct_password:
# #         print("Access Granted")
# #         break
# #     else:
# #         attempts+=1
# #         print("Incorrect Attempts left:",max_attempt-attempt)

# # if attempt==max_attempt:
# #     print("Access Denied")
 

# correct_username = "admin"
# correct_password = "1234"

# attempt = 0
# max_attempt = 3

# while attempt < max_attempt:
#     username = input("Enter Username: ")
#     password = input("Enter Password: ")

#     if username == correct_username and password == correct_password:
#         print("Access Granted")
#         break
#     else:
#         attempt += 1
#         print("Incorrect. Attempts left:", max_attempt - attempt)

# if attempt == max_attempt:
#     print("Access Denied")

#type of arguments/parameters


# def hello(a,b,c):
#     print(a+b+c)

# hello(12345678,3,3,)
# hello(12345678,3,3,)
# hello(12345678,3,3)

# how to frequency ushing dictionary a

# l=[1,1,1,1,1,1,]
# d={}
# for i in l:
#     if i in d:
#         d[i]+=1
#     else:
#         d[i]=1
# print(d)












































