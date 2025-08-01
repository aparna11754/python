name = "Harry" #input("Enter Name: ")
marks = "100" #input("Enter Marks: ")
phoneNo = "9876543210" #input("Enter Phone Number: ")

s = "The name of the student is {}, his marks are {} and phone number is {}".format(name, marks, phoneNo)
print(s)


print("-------------")

table = [str(7*i) for i in range(1,11)]
s = "\n".join(table)
print(s)

print("-------------")

def divisible5(n):
    if(n%5 == 0):
        return True
    return False
a = [1,2,4,5345,3523,34545,3423,35465,452342]
f = list(filter(divisible5, a))
print(f)


print("-------------")

from functools import reduce
l = [1988,786,2,4,5345,3523,34545,3423,35465,452342]
def greater(a,b):
    if(a>b):
        return a
    return b
print(reduce(greater,l))


print("------------------")

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

# $ flask --app hello run
#  * Serving Flask app 'hello'
#  * Running on http://127.0.0.1:5000 (Press CTRL+C to quit)

app.run()