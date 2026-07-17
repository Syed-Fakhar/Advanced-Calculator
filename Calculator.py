PI = 3.141592653589793

y = input("do you need any calculation: " + "YES/NO: ")

while y != 'NO' and y != 'no':
    a = int(input("Enter the first number (or angle for sin/cos): "))
    b = int(input("Enter the second number (ignore for sin/cos): "))
    c = input("Which operator (+, -, /, *, %, sin, cos): ")
    
    if c == "+":
        print(a + b)
    elif c == "-":
        print(a - b)
    elif c == "*":
        print(a * b)
    elif c == "%":
        print(a % b)
    elif c == "/":
        if b != 0:
            print(a / b)
        else:
            print("Error: Division by zero is not allowed.")
            
    elif c == "sin":
        x = a * (PI / 180)
        total, term = x, x
        for i in range(3, 20, 2):
            term = -term * x * x / (i * (i - 1))
            total += term
        print("Result:", total)
        
    elif c == "cos":
        x = a * (PI / 180)
        total, term = 1, 1
        for i in range(2, 20, 2):
            term = -term * x * x / (i * (i - 1))
            total += term
        print("Result:", total)
        
    else:
        print("Wrong Choice")
        
    y = input("You want again: ")