def add_numbers(a, b):
    """
    This function takes two numbers as input
    and returns their sum.
    """
    return a + b

def subtract_numbers(a, b):
    """
    Returns the difference between two numbers.
    """
    return a - b

if __name__ == "__main__":
    num1 = 50
    num2 = 10
    result = add_numbers(num1, num2)
    print(f"The sum of {num1} and {num2} is {result}")
    print(f"Subtraction result: {subtract_numbers(num1, num2)}")

