import math

def divide(a, b):
    if b == 0:
        return None
    return a / b

def calculate_average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)
