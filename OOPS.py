
# #Object oriented approch
# #Jis class ka object hoga usi class ka attribute aur method access kr payenge

# # a = 10 #variable
# # def sample(): #Functions
# #     pass



# # class SharmaVishnu:
# #     a = 10 #Attribute

# #     def show(self): #Method
# #         print("Chole bhature")
 

# # class SagarGaire:
# #     def show2(self):
# #         print('Sagar gaire Cheese Sandwich')


# # patel_nagar = SagarGaire()
# # patel_nagar.show2()

# # mp_nagar = SharmaVishnu()
# # print(mp_nagar.a)
# # mp_nagar.show()
# # print(mp_nagar.a)

# # indrapuri = SharmaVishnu()
# # indrapuri.show()
# # print(indrapuri.a)

# # new_market = SharmaVishnu()
# # new_market.show()
# # print(new_market.a)



# # class SharmaVishnu:
# #     a = 10

# #     def show(self):
# #         print ("chole bhature")

# #     def display(self):
# #         self.name = 'salman khan'
# #         print(f"name is {self.name}")

# # mp_nagar = SharmaVishnu
# # mp_nagar.display()            


# # methods -> classmethod , staticmethod

# # class SharmaVishnu:
# #     def __init__(self,waiters,tables,chairs):
# #         self.waiters = waiters # instence attribute
# #         self.tables = tables
# #         self.chairs = chairs
# #         print ("constructor function is called")


# #     def show (self):
# #         print(f"waiter name is beautyful {self.waiters}")
# #         print(f"no. of tables{self.tables}")
# #         print(f"no. of chairs{self.chairs}")

# # indrapuri = SharmaVishnu('nathulal' , 20, 10)
# # indrapuri.show()            



# # you guys have to create a class as information and accept name and age from user and just print the name and age of the user


# # class Info:
# #     def __init__(self,name,age):
# #         self.name = name
# #         self.age = age

# #     def show(self):
# #         print(f"name is {self.name} and age is {self.age}")

# # obj = Info("Ramesh",21)
# # obj.show()



# # create a class bank and as class initalize it must ask the balance of user and if user calls method deposite then it should ask money to be deposite and add it to balance then display updated balance

# # class Bank:
# #     def __init__(self,balance):
# #         self.balance = balance

# #     def deposite(self,amount):
# #         self.balance += amount
# #         print(f"updated balance is {self.balance}")

# # obj2 = Bank(1000)
# # obj2.deposite(500)        



# # class RajHans:
# #     def __init__(self,name):
# #         self.name = name

# #     def __str__(self): # jab object ya class ki location / address show na krna ho
# #         print(self.name)

# # obj = RajHans("Rajhans Restaurant")
# # obj.__str__()         


# # class Student:
# #     collage = "SIRT" # class attribute

# #     @classmethod  # Decorator
# #     def change_collage(cls,new_name):
# #         cls.collage = new_name
# #         print(f"collage is {new_name} ")

# # stud1 = Student()
# # print(stud1.collage )
# # stud1.change_collage("LNCT")        

# # class method
# # static method




# # class SharmaVishnu:
# #     def __init__(self,waiter):
# #         self.waiter = waiter

# #     def show(self):
# #         print(f"waiter name is {self.waiter}") 

# # obj = SharmaVishnu("nathulal")
# # obj.show()



# # class SharmaVishnu:
# #     def __init__ (self,waiter):
# #         self.waiter = waiter

# #         @staticmethod
# #         def show(waiter):
# #             print("Name is:" ,waiter)

# # obj = SharmaVishnu("nathulal")
# # SharmaVishnu.show("nathulal")









# # class method#


# # class sagargaire:
# #     def ___int___(self,name):
# #         self.name=name
# #     dish="paneer kulcha"

    


# #     def show(cls):
# #         print(f"dish is {cls.dish}")


# # obj1=sagargaire('paneer sandwich')
# #obj1.show()






# # #Statics mehtod

# # class Sagargaire:


# #     @staticmethod
# #     def show():
# #         print("where are you from")

# # obj=Sagargaire()
# # obj.show()








# #Inheritance

# # Single level inheritance-jaddu ->rohit ko power di
# # Single	
# # Multiple	
# # Multilevel	
# # Hierarchical	
# # Hybrid




# # class Animal:
# #     def __init__(self,name,age):
# #         self.name=name#Instance attribute
# #         self.age=age
# #         self.can_walk=True
# #         self.__gender="male"

# #     def show(self):
# #         print(f"Name is {self.name} and age is {self.age} and can walk {self.can_walk}")
    

# #     def sleep(self):
# #         self.can_walk=False
    
# #     def gender(self):
# #         print(f"Gender of my animal is {self.__gender}")



# # class Cat(Animal):
# #     def __init__(self, name, age,breed):
# #         super().__init__(name, age)
# #         self.breed=breed
    
    
# #     def show2(self):
# #         print(f"THis is cat class {self.name},{self.age},{self.breed}")

    


# # obj=Cat("Rocky",3)
# # obj.show()
# # obj.show2()

# # obj=Cat("Tom",1)
# # obj.sleep()
# # obj.show()


# # obj=Cat("Tom","Persian")
# # obj.Cat()
# # obj.show2()

# # obj=Cat("tom",2,"persian")
# # obj.gender()










# #protected python mein nhi kar sakte
# #overloading python mein nhi kar sakte\
# #data abstraction python mai directlu use nhi hota



# # # Polymorphism > compile time> run time> method overwriting > run time > method overriding 
 

# # # METHOD OVERLOADING
# # class Sample:
# #     def add(self,a,b):
# #         print(a+b)


# #     def add(self,a,b,c):
# #         print(a+b+c)    

# # obj = Sample()
# # obj.add(10,30,4)    #TypeError: Sample.add() missing 1 required positional argument: 'c'

# # # METHOD OVERRIDING(Duck typing)
# # class Parents:
# #     def skill(self):
# #         print("this is parent class")
# #     def show(self):
# #         print("this is devraj")    
    
# # class Child(Parents):
# #     def skill(self):
# #         print("This is child class")

# #     def show(self):
# #         print("this is divyansh")
    
# # obj2 = Parents()
# # obj2.skill()

# # obj = Child()
# # obj.skill()
# # obj.show()







# # class Bank:
# #     def __init__(self, name, pin, account):
# #         self.__balance = 10000
# #         self.name = name
# #         self.pin = pin
# #         self.account = account

# #     def update(self, balance):
# #         self.__balance += balance
# #         print(self.name, self.__balance, self.pin, self.account)


# # class Worldbank(Bank):
# #     def update(self, balance):
# #         self._Bank__balance -= balance
# #         print(self.name, self._Bank__balance, self.pin, self.account)


# # obj = Worldbank("Dev", 1234, 1111)
# # obj.update(5000)



# # BankApp-Data base
# #webapp,mobile

# #ABC(Abstract Base classs)
# #abstractmethod-jab bhi hoga inheritace mein hoga





# # from abc import ABC,abstractsmethod


# # class Sharmavishnu(ABC):
# #     def greet(self):
# #         print("welcome to sharma vishnu class")


# #     @abstractsmethod
# #     def menu(self):
# #         pass

# #     @abstractsmethod
# #     def details(self):
# #         pass

# # class Minal(Sharmavishnu):
# #     def show(self):
# #         print("this is Minal class ")

# #     def menu(self):
# #         print("paneer kulche,paneer cheese sandwich")

# #     def details(self):
# #         print("you are the one")



# # obj=Sharmavishnu
# # obj.details()
# # obj.greet()
# # obj.menu()
# # obj.show()


# # from abc import ABC ,abstractmethod
# # class Bankapp(ABC):
# #     def database(self):
# #         print("Data base create and Accessed...")

# #     @abstractmethod
# #     def account(self):
# #         pass


# # class Webapp(Bankapp):
# #     def account(self):
# #         print("Account Accessed")
        
        
# # class Mobapp(Bankapp):
# #     def account(self):
# #         print("This ccount of mobapp class")

# # obj=Webapp       
# # obj.database()       
# # obj.account()


# print('')





for i in range(3):
    print("hello world")
else:
    print("'what ")