class Calculator:
    def __init__(self):
        self.number1 = 0
        self.number2 = 0
        self.result = 0
        self.operation = ""
    
    def calculate(self):
        if self.operation == "+":
            self.result = self.number1 + self.number2
        elif self.operation == "-":
            self.result = self.number1 - self.number2
        elif self.operation == "*":
            self.result = self.number1 * self.number2
        elif self.operation == "/":
            if self.number2 != 0:
                self.result = self.number1 // self.number2
            else:
                self.result = "Eror"