#Encapsulation

# Encapsulation -> class ke andr ka data outsider ne dekh sake

# Attributes
# 1. Public -> accessible from outside the class
# 2. Private -> not accessible from outside the class
# 3. Protected -> accessible in subclass only



# class Encapsu:     
#     def __init__(self):         
#         self.name = "This is public attribute"         
#         self._age = "This is protected attribute"         
#         self.__year = "This is private attribute"  

#     def show(self):     
#         print(self.name)     
#         print(self._age)     
#         print(self.__year)  

# obj = Encapsu() 
# obj.show()





















# class Sample:
#     def __int__(self,a1,a2,a3):#Getter
#         self.a1="this is public"
#         self.__a2="This is Private"
#         self._a2="This is Protected"

#     def show(self):
#         print(self.a1)
#         print(self.__a2)
#         print(self._a3)


#         def change(self):#Setter
#             self.__a2="This is not Public Attribute"



# obj=Sample(1,2,3)
# obj.show()
# obj.change()




# class Sharmavishnu:
#     def __init__(self,dish,price):
#         self.dish=dish
#         self.price=price
#         self.__revenue=100000

#     @property #getter
#     def show(self):
#         print(f"dish is {self.dish}")
#         print(f"price is {self.price}")
#         print(f"revenue is {self.__revenue}")
   
   
#     @show.setter #setter of show method
#     def change_dish(self,new):
#         self.__revenue=new


# dev=Sharmavishnu("paneer kulche,3+ kulche,180")
# dev.show()


#Agar private attribute ko method se change kr rhe hai toh setter hota hai

#Agar private attribute ko method se call kar rahe ho toh getter hota hai

class Bank:
    def __init__(self,name,age, address):
        self.name=name
        self.age=age
        self.address=address
        self.__balance=50000

    @property   #Getter 
    def show(self):
        print(f"name is {self.name}")
        print(f"age is {self.age}")
        print(f'address is {self.address}')
        print(f"amount is {self.__balance}")
    @show.setter
    def change_balance(self,amount):
        self.__balance+=amount


user=Bank("dev",54,"nahi pata")
user.show


# @property--decorater



