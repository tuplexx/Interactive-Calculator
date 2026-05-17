class Calculator:
    def __init__(self):

        self.history = []

    def calculate(self, num1: float, num2: float, operation: str):

        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                result = "Error: Division by 0!"
            else:
                result = num1 / num2
        else:
            result = "Error: Invalid operation!"

        calculation_record = {
            "Number 1": num1,
            "Operation": operation,
            "Number 2": num2,
            "Result": result
        }
        self.history.append(calculation_record)
        return result

    def get_history(self):
        return self.history