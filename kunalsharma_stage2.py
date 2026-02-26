#Stage2: Add result checck
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+): ")
if operator == '+':
    result = num1 + num2
print("Result: ", result)
if operator == '-':
    result = num1 - num2
print("Result: ", result)
# Result check
if result > 0:
    print("positive")
elif result < 0:
    print("negative")
else:
    print("zero")
    