class Employee:
    language = "Py" 
    salary = 1200000

    @staticmethod
    def greet():
        print("Good Morning")

    def getInfo(self):
        print(f"The lauguage is {self.language} and the salary is {self.salary}")
    
   

harry = Employee
harry.language = "JavaScript"
harry.greet()
harry.getInfo(harry)
Employee.getInfo(Employee)

# self refers to the instance of a class. It is automatically passed with a function cell from an object
