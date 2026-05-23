num1 = int(input("Put the first number here"))
num2 = int(input("Put the second number here"))
op = str(input("+,-,/,*,%,**"))

if op == "+":
    add = num1 + num2 
    print("Your addition result is:",add)
elif op == "-":
    subtract = num1 - num2
    print("Your subtraction result is:",subtract)
elif op == "/":
    divide = num1/num2
    print("Your division result is:",divide)
elif op == "*":
    multiply = num1 * num2
    print("Your multiplication result is",multiply)
elif op == "%":
    modolus = num1 % num2
    print("Your modolus result is",modolus)
elif op == "**":
    power = num1 ** num2
    print("Your power result is",power)
else:
    print("We don't have that operation")
