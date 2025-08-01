class Employee:
    name = "Harry"
    company = "ITC"
    def show(self):
        print(f"The name is {self.name} and the company is {self.company}")

class Coder:
    language = "Java Script"
    def printLanguage(self):
        print(f"Out of all the langua here is your language {self.language}")

class Programer(Employee, Coder):
    comapany = "ITC Infotech"
    def showlanguage(self):
        print(f"The name of the comapny is {self.comapany} and he is good at {self.language} language and the employee name is {self.name}" )


a = Programer()

a.show()
a.printLanguage()
a.showlanguage()

