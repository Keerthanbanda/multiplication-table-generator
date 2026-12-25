again = "yes"

while again == "yes":
    number = input("Enter number: ")

    while not number.isdecimal():
        print("Invalid Number!")
        number = input("Enter number: ")

    number = int(number)

    for i in range(1, 11):
        print(number, "x", i, "=", number * i)

    again = input("Generate another table? (yes/no): ").lower()

print("Goodbye!")
