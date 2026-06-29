class Calculator:
    num = 100

    def __init__(self, a, b):
        #The below variable first/Second Number are instance variables
        self.firstNumber = a
        self.secondNumber = b

    def getData(self):
        print("I'm executing a method in a class")

    def sum(self):
        return self.firstNumber + self.secondNumber + Calculator.num

obj = Calculator(2, 3)
obj.getData()
print(obj.num)

#Example of Instance variable changing values
obj = Calculator(2, 1)
obj.getData()
print(obj.num)

print(obj.sum())