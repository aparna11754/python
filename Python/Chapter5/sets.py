s = set() # empty set
a = {1,3,566,6,3,3,3,3,3}

print(a) # it doesnot store dublicate and it wil give random order

# property of sets
#1. Sets are ubordered
#2. Sets are Unindexed
#3. There is no way to change items in sets
#4. Sets can't contain dublicate value

s= set()
n = input("Enter the number 1: ")
s.add(int(n))
n = input("Enter the number 2: ")
s.add(int(n))
n = input("Enter the number 3: ")
s.add(int(n))
n = input("Enter the number 4: ")
s.add(int(n))
n = input("Enter the number 5: ")
s.add(int(n))
n = input("Enter the number 6: ")
s.add(int(n))
n = input("Enter the number 7: ")
s.add(int(n))
n = input("Enter the number 8: ")
s.add(int(n))
print(s)


s= set()
s.add(2)
s.add(2.0)
s.add("2")
print(len(s))