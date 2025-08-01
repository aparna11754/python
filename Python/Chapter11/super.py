class Emplouyee:
    def __init__(self):
        print("Constructor of employee")

class Programmer(Emplouyee):
    def __init__(self):
        super().__init__()
        print("Constructor of Programmer")

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor of manager")

a= Manager()
