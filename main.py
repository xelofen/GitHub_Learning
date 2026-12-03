print("Hello GitHub")
def divide(num1,num2):
    print(num1/num2)
try:
    divide(100,10)
except ZeroDivisionError:
    print("you can't divide any number to (0)")