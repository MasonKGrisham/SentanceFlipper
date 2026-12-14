def add(x, y):
    return x + y
def subtract(x , y):
    return x - y
def multiply(x , y):
    return x * y
def divide(x , y):
    if y == 0:
        return "Division by zero"
    return x / y

print("Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Exit")

while True:
    values_1= float(input("Enter First #: "))
    values_2= float(input("Enter Second #: "))


    function = input("Enter Number of function:")
    if function == "1":
        print("Answer:", add(values_1 ,values_2), "Done");
    elif function == "2":
        print("Answer:", subtract(values_1 ,values_2), "Done");
    elif function == "3":
        print("Answer:", multiply(values_1 ,values_2) , "Done");
    elif function == "4":
        print("Answer:", divide(values_1 ,values_2) , "Done");
    elif function == "5":
        print("Exit")

    else: print("Invalid Function")


    Return = (input("Reset (Y/N): "))
    if Return != "Y":
        break

