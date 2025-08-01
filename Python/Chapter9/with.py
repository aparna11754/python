# with open("file.txt") as f:
#     print(f.read())
# f.close()



# print("-----------------")
# fi = open("poem.txt")
# content = fi.read()
# if ("twinkle" or "Twinkle" in content):
#     print("Twinkle is present in the poem ")
# else:
#     print("Twinkle is not present in the poem ")
# fi.close()



# print("-----------------")
# with open("log.txt") as f:
#     content = f.read()
# if ("Python" in content):
#     print("Python is present")
# else:
#     print("Python is not present")




print("-----------------")
with open("log.txt") as f:
    lines = f.readlines()
lineno = 1
for line in lines:
    if ("Python" in line):
        print(f"Python is present. Line No is {lineno}")
    else:
        print("Python is not present")
    lineno +=1