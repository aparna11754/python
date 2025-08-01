# OOPs (object Oriented Program) is the most popular approach in the programing
# This concept focus on using reusuable code (DRY Pronciple)(DRY = Do not Repeat Yourself)

# Class - cliass is the blue print to create object

class Employee:
    name = "Harry"
    language = "Py"
    salary = 1200000

harry = Employee
print(harry.name, harry.language)


# Object - object is the intantiation of the class 
# Abstraction and Encapculation - object of the given class can invoke the methods avalable to it without reveling the 
#                                 implementation detailed to the user

# Modlling a problem in OOPs
# Noun -> Class -> Employee
# Adjective -> Attributes -> name, age, salary
# Verbs -> Methods -> getSalary(), increment()

class Employee:
    language = "Py" # class attribute
    salary = 1200000 # class attribute

harry = Employee
harry.name = "Harry" # object/instance attribute
harry.language = "JavaScript"
print(harry.name, harry.language,harry.salary )

# Here the name is the object/instance attribute and the language and salary is the class attribute as it directly belong to class
# Instance attrbutes take preference over class attributes during assignment and retrival