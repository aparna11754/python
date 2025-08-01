'''
Whenever the python program is run then it load in the memory.
Memory is RAM (Random Access Memory)
Volatile, Non-Volatile and Persist
Volatile- Where the data not persist, it is in ram for temperlearly---RAM
Non-Volatile--- HDD (Hard Disk)
'''

# f= open("file.txt", "r")
# data = f.read()
# print(data)
# f.close()

# '''
# Type of files
# 1. Text Files (.txt, .c etc)
# 2. Binary Files (.jpg, .dta etc)
# '''
# print("-----------------")
# f= open("file.txt", "r")
# data = f.readlines()
# print(data, type(data))
# f.close()



# print("------------------")
# f= open("file.txt", "r")

# line1 = f.readline()
# print(line1, type(line1))
# line2 = f.readline()
# print(line2, type(line2))
# line3 = f.readline()
# print(line3, type(line3))
# line4 = f.readline()
# print(line4, type(line4))
# line5 = f.readline()
# print(line5, type(line5))
# line6 = f.readline()
# print(line6, type(line6))
# line7 = f.readline()
# print(line7=="", type(line7))

# f.close()




# print("------------------")
# f= open("file.txt")
# line = f.readline()
# while(line != ""):
#     print(line)
#     line = f.readline()

# f.close()


# print("--------------")
# with open("file.txt", "r") as f:
#     content= f.read()
# contentNew = content.replace("donkey", "####").replace("Donkey", "####")

# with open("file.txt", "w") as f:
#     f.write(contentNew)

print("----------")
words = ["donkey", "bad", "Donkey", "ganda"]

with open("file.txt", "r") as f:
    content= f.read()
for word in words:
    content= content.replace(word, "#" * len(word))

with open("file.txt", "w") as f:
    f.write(content)
