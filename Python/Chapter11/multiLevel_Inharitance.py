class Employee:
    a=1

class Programer(Employee):
    b=2

class Manager(Programer):
    c=3

o = Employee()
print(o.a)

p = Programer()
print(p.a)
print(p.b)

q = Manager()
print(q.a)
print(q.b)
print(q.c)