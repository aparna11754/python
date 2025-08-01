'''
r- open for reading
w- open for writing
a- open for appeneding
+- open for update
'rb'- open for read in binary mode
'rt'- open for read in text mode
'''

# str = "Aparna is amazing. "
# f= open("myfile.txt","a")
# f.write(str)
# f.close()


print("-----------------")
# Generate table from 2 to 20

def generateTable(n):
    table = ""
    for i in range(1, 11):
        table +=(f"{n} X {i} = {n*i}\n")

        with open(f"tables/table_{n}","w") as f:
            f.write(table)
            f.close()

for i in range(2,21):
    generateTable(i)