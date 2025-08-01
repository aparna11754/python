class Programmer:
        company = "Microsoft"

        def __init__(self, name, salary, pin):
            self.name = name
            self.salary = salary
            self.pin = pin

p= Programmer("Harry", 1200000, 245001)

print(p.name, p.salary, p.pin, p.company)


print("---------------------")
class Calculater:
    def __init__(self, n):
        self.n = n

    def square(self):
        print(f"Square of the number is:- {self.n*self.n}")

    def cube(self):
        print(f"Cube of the number is:- {self.n*self.n*self.n}")
    
    def squareRoot(self):
        print(f"Square root of the number is:- {self.n**1/2}")

    @staticmethod
    def hello():
         print("Hello There!")
    
a = Calculater(4)
a.hello()
a.square()
a.cube()
a.squareRoot()


print("---------------------")
class Demo:
    a=4

o=Demo()
print(o.a) # Prints the class attribute because the instance attribute is not present
o.a= 0 # Instance attribute is set
print(o.a) # Prints the instance attribute because the instance attribute is present
print(Demo.a) # Print the class attribute

from random import randint
print("---------------------")
class Train:
    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self, fro, to):
        print(f"Ticket is book in the train No:- {self.trainNo} from {fro} to {to}")

    def getStatus(self):
            print(f"Train No:- {self.trainNo} is running on time")

    def getFare(self, fro, to):
        print(f"Ticket Fare book in the train No:- {self.trainNo} from {fro} to {to} is {randint(222, 5555)}")


t = Train(12399)
t.book("Rampuur", "Delhi")
t.getStatus()
t.getFare("Rampuur", "Delhi")
