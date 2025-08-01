for i in range(5):
    print(i)

for i in range(0,100,5):    # This is range(start, stop, step_size) which means it will jump the step size from start to stop
    print(i)


print("------------")
# list
l = [1,4,56,78,99,23]

for i in l:
    print(i)


print("------------")
# tupple
t =(1,4,56,78,99,23)

for i in t:
    print(i)


print("------------")
# string
s = "harry"
for i in s:
    print(i)


print("------------")
for i in range(100):
    if(i==35):
        break
    print(i)



print("------------")
for i in range(100):
    if(i%2==0):
        continue
    print(i)



print("------------")
for i in range(100):
    pass
for i in range(20):
    if(i%2==0):
        continue
    print(i)