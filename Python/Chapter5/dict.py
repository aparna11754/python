d = {} # empty dictinary
marks = {
    "Harry": 100,
    "Subham": 56,
    "Rohan": 25
}

print(marks,type(marks))

# Properties of dictinaries
#1. it is unordered
#2. it is mutable
#3. it is indexed
#4. can't contain dublicate keys

words ={
    "Billi": "Cat",
    "Kutta": "Dog",
    "Sher": "Lion",
    "Madad": "Help",
    "Kursi": "Chair"
}

word = input("Enter the word in hindi to get in english translation: ")

print(words[word])

d = {}

name = input("Enter the frieds name: ")
lang = input("Enter the language: ")
d.update({name: lang})

name = input("Enter the frieds name: ")
lang = input("Enter the language: ")
d.update({name: lang})

name = input("Enter the frieds name: ")
lang = input("Enter the language: ")
d.update({name: lang})

name = input("Enter the frieds name: ")
lang = input("Enter the language: ")
d.update({name: lang})

print(d)