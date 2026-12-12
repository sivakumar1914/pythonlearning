
from calculator import BIA


def main():
    # Hardcoded sample values for demonstration
    num1 = 20
    num2 = 5
    

    print(f"--- Testing Calculator with {num1} and {num2} ---")

    # Calling basic functions from calculator.py
    calc = BIA()
    sum_result = calc.add(num1, num2)
    diff_result = calc.subtract(num1, num2)

    print(f"Addition:       {sum_result}")
    print(f"Subtraction:    {diff_result}")
    

    


# Entry point check
if __name__ == "__main__":
    main()

