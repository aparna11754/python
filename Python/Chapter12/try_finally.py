try:
    a = int(input("Hye, Enter a a number: "))
    print(a)

except Exception as e:
    print(e)

finally:
    print("I am inside finally") # finally is used in methods




print("-------------------")
def main():
    try:
        a = int(input("Hye, Enter a a number: "))
        print(a)
        return

    except Exception as e:
        print(e)
        return

    finally:
        print("I am inside finally") 

    print("I am inside finally2")

main()