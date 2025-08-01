a= 89
def fun():
    global a # the globle keyword change the globle variable with local veriable
    a= 3
    print(a)

fun()
print(a)