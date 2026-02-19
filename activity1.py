try:
    num= int(input("Enter a number: "))
    print("The number you entered was: ")
except ValueError as ex:
    print("Exception:", ex)