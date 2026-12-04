print("Hello GitHub")
def divide(num1,num2):
    print(num1/num2)
try:
    divide(100,10)
except ZeroDivisionError:
    print("you can't divide any number to (0)")

class Mobile:
    def __init__(self,color,price,count):
        self.color = color
        self.price = int(price)
        self.count = int(count)
    def show_color(self):
        print("your phone color is :",self.color)
    def count_price(self):
        print("Total price is :",self.price * self.count)

info = Mobile("Black",2000,2)
info.count_price()
info.show_color()
def plus(num1,num2):
    print(num1+num2)
plus(20,10)
print("This is my project")
print("miu")