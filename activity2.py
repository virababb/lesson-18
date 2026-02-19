try:
    num1, num2 = eval(input("Enter two numbers, separated by a comma: "))
    result = num1/num2
    print("The answer is", result)

except ZeroDivisionError:
    print("Division by 0 is errror")

except SyntaxError:
    print("Comma is mising they should be sparated with a comma like 1,2")

except:
    print("wrong input")

else:
    print("No error")

finally:
    print("this will execute no matter what")