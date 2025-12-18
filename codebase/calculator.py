#!/usr/bin/env python3
"""
Simple command-line calculator.

It supports addition, subtraction, multiplication, and division.
The user can enter an expression like:
    5 + 3
or
    10 / 2

The program will output the result or an error message for invalid input.
"""

import sys
import operator

# Mapping from operator symbol to function
OPS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}


def evaluate(expr: str):
    """
    Parse a simple binary expression of the form:
        <number> <operator> <number>

    Returns the result or raises ValueError for malformed input.
    """
    parts = expr.strip().split()
    if len(parts) != 3:
        raise ValueError("Expression must have exactly three parts: number operator number")

    left_str, op, right_str = parts

    # Convert operands to float (or int if possible)
    try:
        left = float(left_str) if '.' in left_str else int(left_str)
        right = float(right_str) if '.' in right_str else int(right_str)
    except ValueError as e:
        raise ValueError(f"Invalid number format: {e}")

    if op not in OPS:
        raise ValueError(f"Unsupported operator '{op}'. Use one of +, -, *, /")

    # Division by zero guard
    if op == '/' and right == 0:
        raise ZeroDivisionError("division by zero is undefined")

    return OPS[op](left, right)


def main():
    if len(sys.argv) == 2:
        # Allow passing the whole expression as a single argument
        expr = sys.argv[1]
    else:
        # Interactive mode: read from stdin
        expr = input("Enter calculation (e.g., '5 + 3'): ")

    try:
        result = evaluate(expr)
        print(f"Result: {result}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()