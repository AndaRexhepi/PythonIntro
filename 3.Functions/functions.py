# 1. Create a function that prints "Hello World!"

def hello():
    print("Hello World!")

hello()


# 2. Create a function that returns "Hello I am returned by the function!"

def returnhello():
    return "Hello I am returned by the function!"

result = returnhello()

print(returnhello())
print(result)


# 3. Create a function that returns a value from the parameters"

def returnParameter(name):
    return f"Hello {name}"

print(returnParameter("Anda"))

result = returnParameter("Anda")

# 4. Create a function with multiple parameters

def returnNums(num1, num2, num3):
    return f"{num1} {num2} {num3}"

result = returnNums(1, 2, 3)
print(result)


# 5. Create a function with default parameters

def nameAndAge(name, age = 10):
    return f"My name is {name} and my age is {age}"

print(nameAndAge("Anda"))


# 6. Create a function with a local variable

def addNumbers(num1, num2):
    addition = num1 + num2
    return addition

print(addNumbers(5, 2))


# 7. Create a function that uses a global variable

number = 10

def returnNumber(number):
    return number

print(returnNumber(number))


# 8. Create a function that uses the global keyword for a local variable

def returnName():
    global name
    name = "Anda"
    return name

name

