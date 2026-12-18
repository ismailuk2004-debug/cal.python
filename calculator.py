print(" this is my python calculator")

while True: 
    print("\n choose an operation:")
    print("1.addition (+)")
    print("2.subtraction(-)")
    print("3.multiplication (*)")
    print("4.division (/)")
    print("5.exit")

    choice = input("\nenter your choice (1-5): ")

    if choice == "5":
        print("thanks for using my calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("this is an invalid choice! try again.")
        continue

    try:
        num1 = float(input("enter first number: "))
        num2 = float(input("enter second number: "))

        if choice == "1":
            result = num1 + num2
            print("result:", result)
        elif choice == "2":
            result = num1 - num2
            print("result:", result)
        elif choice == "3":
            result = num1 * num2
            print("result:", result)
        elif choice == "4":
            if num2 == 0:
                print("error: you can't divide by zero!")
            else:
                result = num1 / num2
                print("result:", result)
    except ValueError:
        print("please enter valid number!")
