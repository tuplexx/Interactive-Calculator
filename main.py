from models import Calculator


def main():
    my_calc = Calculator()

    print("      CALCULATOR         ")
    print("Enter tasks. Type 'exit' to quit.\n")

    while True:
        user_input = input("Enter FIRST number (or 'exit'): ").strip()

        if user_input.lower() == 'exit':
            break

        try:
            num1 = float(user_input)
        except ValueError:
            print("Invalid number!")
            continue

        operation = input("Enter operation (+, -, *, /): ").strip()

        user_input2 = input("Enter SECOND number: ").strip()
        try:
            num2 = float(user_input2)
        except ValueError:
            print("Invalid second number!")
            continue

        result = my_calc.calculate(num1, num2, operation)
        print(f"-> Result: {result}\n")
        print("-" * 40)

    history = my_calc.get_history()

    if history:
        choice = input("\nWould you like to review the calculation history? (yes/no): ").strip().lower()

        if choice == 'yes':
            print()
            print("         CALCULATOR HISTORY      ")

            for index, record in enumerate(history, 1):
                n1 = record["Number 1"]
                op = record["Operation"]
                n2 = record["Number 2"]
                res = record["Result"]

                if isinstance(res, str):
                    print(f" [{index}]  {n1} {op} {n2}  -->  {res}")
                else:
                    print(f" [{index}]  {n1} {op} {n2}  =  {res}")
        else:
            print("\nHistory was hidden by user choice.")
    else:
        print("\nNo calculations made in this session.")


if __name__ == "__main__":
    main()
