def http_status(status):
    match status:
        case 200:
            return "ok"
        case 404:
            return "not found"
        case 500:
            return "internal server error"
        case _:
            return "unknown status"
print(http_status(50033))


# merge the dictionary)
print("----------------")
dict1 = {'a':1, 'b':2}
dict2 = {'b':3, 'd':4}

merged = dict1 | dict2
print(merged)


# We can use multiple context manager in a single 'with' statement 
# with(
#     open('file1.txt') as f1,
#     open('file2.txt') as f2
# ):