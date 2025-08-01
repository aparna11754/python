# \n will change the line 
# \t will give the tab space
# \" \" indecates the " " in the " "

a = "Harry is a good boy\nbut not a\tbad \"boy\""

print(a)

name= input("Enter the name of the user: ")
print(f"Good Afternoon {name}")

latter = '''Dear <|Name|>, \nYou are selected!\n<|Date|>'''
print(latter.replace("<|Name|>", "Harry").replace("<|Date|>", "28/02/1900"))