def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("division by zero")
    return a / b


def main():
    while True:
        print("\nchoose an operation:")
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
                print("result:", add(num1, num2))
            elif choice == "2":
                print("result:", subtract(num1, num2))
            elif choice == "3":
                print("result:", multiply(num1, num2))
            elif choice == "4":
                print("result:", divide(num1, num2))
        except (ValueError, ZeroDivisionError) as error:
            print("error:", error)


if __name__ == "__main__":
    main()
