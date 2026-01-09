# ------------------------------
# basics.py
# Beginner Python practice
# ------------------------------

# ---- Variables ----
x = 10
y = "Alice"
z = 3.14

print("Variables:")
print("x =", x)
print("y =", y)
print("z =", z)
print()

# ---- Numbers ----
a = 5
b = 2

print("Numbers:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)      # division gives float
print("a // b =", a // b)    # integer division
print("a % b =", a % b)      # modulo
print("a ** b =", a ** b)    # exponent
print()

# ---- Strings ----
name = "python"
greeting = "Hello"

print("Strings:")
print(name.upper())       # uppercase
print(name.capitalize())  # capitalize first letter
print(greeting + " " + name)  # concatenation
print("Length of name:", len(name))
print()

# ---- Comparison Operators ----
num1 = 7
num2 = 5

print("Comparisons:")
print("num1 == num2:", num1 == num2)
print("num1 != num2:", num1 != num2)
print("num1 > num2:", num1 > num2)
print("num1 < num2:", num1 < num2)
print("num1 >= num2:", num1 >= num2)
print("num1 <= num2:", num1 <= num2)
print()

# ---- Conditional Statements ----
print("Conditionals:")
if num1 > num2:
    print("num1 is bigger than num2")
elif num1 == num2:
    print("num1 is equal to num2")
else:
    print("num2 is bigger than num1")
print()
