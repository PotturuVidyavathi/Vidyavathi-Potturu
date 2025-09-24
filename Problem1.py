 
# Problem-1: Create a small calculator which performs operations such as Addition, Subtraction, Multiplication and Division using class.
#   Calculator inputs :> ‘a’, ‘b’ and ‘type of operation’
#   Datatype :> ‘a’ = double, ‘b’ = double, ‘type of operation’ = string
 


class calculator():
    def __init__(self,a:int,b:int,operation:str):
        self.a =a
        self.b = b
        self.operation = operation.lower()

    def calculation(self):
        if self.operation == "add":
            return self.a + self.b
        elif self.operation == "sub":
            return self.a - self.b
        elif self.operation == "mul":
            return self.a * self.b
        elif self.operation == "div":
            if self.b != 0:
                return self.a / self.b
            else:
                return "Can't Perform divide with 0"
        else:
            return "Please Enter correct operation"

a = int(input("Enter a number: "))
b = int(input("Enter b number: "))
operation = str(input("Choose operationn(add/sub/mul/div): "))

cal = calculator(a,b,operation)
print("result",cal.calculation())
