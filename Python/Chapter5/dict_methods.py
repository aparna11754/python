marks = {
    "Harry": 100,
    "Subham": 56,
    "Rohan": 25,
    0: "Harry"
}

print(marks.items()) # it gives the list of the key value pair, in the form of tuples
print(marks.keys()) # keys of the marks
print(marks.values()) # values of the marks
marks.update({"Harry": 99, "Ranuka": 100})
print(marks)
print(len(marks))

print(marks.get("Harry2")) # returns None
print(marks["Harry2"]) # returns an error
