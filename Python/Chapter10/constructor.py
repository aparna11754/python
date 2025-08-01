# "Dunder" methods - which start with "__" (2 underscore)

class Employee:
    language = "Py" 
    salary = 1200000 

    def __init__(self): # Dunder Method
        print("I am creating an object")

harry = Employee()
harry.name = "Harry" 
harry.language = "JavaScript"
print(harry.name, harry.language,harry.salary )





print("---------------------")
class Employee:
    language = "Py" 
    salary = 1200000 

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object")

harry = Employee("Harry", 1300000, "JavaScript") 
print(harry.name, harry.salary, harry.language )