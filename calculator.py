x = int(input("Enter a number"))
y = int(input("Enter a number"))

print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Divide")

choice=input("Enter your choice")

if choice == "1":
    result = x + y
    print("Addition:",result)

elif choice == "2":
    result = x - y
    print("Subtraction:",result)

elif choice == "3":
    result = x * y
    print("Multiplication:",result)

elif choice == "4":
     if y == 0:
         print("Cannot divide by zero")
     else:
        result = x / y
        print("Division:", result)
else:
    print("Invalid result")
