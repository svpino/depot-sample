# Some comment
# A new line of comment

from calculator import Calculator


def main():
    calc = Calculator()

    print(f"10 + 5 = {calc.add(10, 5)}")
    print(f"10 - 5 = {calc.subtract(10, 5)}")
    print(f"10 * 5 = {calc.multiply(10, 5)}")
    print(f"10 / 5 = {calc.divide(10, 5)}")
    print(f"10 ^ 5 = {calc.power(10, 5)}")


if __name__ == "__main__":
    main()
