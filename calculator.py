def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1-n2
def multiply(n1, n2):
    return n1*n2
def divide(n1, n2):
    return n1/n2

# assigning functions to dictionary values for easy access

operation={"+":add,
           "-":subtract,
           "*":multiply,
           "/":divide}
def calculator():
    """To perform arithmetic operations on two numbers"""
    should_continue=True
    n1 = float(input("Enter number"))
    while should_continue:
        for symbol in operation:
            print(symbol)
        operation_symbol=input("Pick an operation")
        n2= float(input("Enter second number"))
        #accessing dictionary element and passing argument
        answer= operation[operation_symbol](n1,n2)
        print(f"{n1} {operation_symbol} {n2} = {answer}")
        y_c= input("Enter y if you want to continue calculation or c to start a new calculation")
        if y_c== "y":
            should_continue=True
            n1=answer
        elif y_c=="c":
            should_continue= False
            print("\n"*20)
            calculator()



calculator()