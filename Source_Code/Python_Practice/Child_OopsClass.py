from OopsDemo import Calculator

class childImpl(Calculator):
    num2 = 200

    def __init__(self, a, b):
        super().__init__(2, 10)

    def getCompleteData(self):
        return self.num2 + self.num + self.sum()
    
obj = childImpl()         # type: ignore
print(obj.getCompleteData())