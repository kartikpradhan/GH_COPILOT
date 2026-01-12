import logging
import random

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def generate_f_to_c(f_temp):
    """Convert Fahrenheit to Celsius."""
    c_temp = (f_temp - 32) * 5.0 / 9.0
    logging.info(f"Converted {f_temp}F to {c_temp}C")
    return c_temp


def generate_fibonacci_series(num1):
    """Generate Fibonacci series up to n."""
    fib_series = []
    a, b = 0, 1
    while len(fib_series) < num1:
        fib_series.append(a)
        a, b = b, a + b
    logging.info(f"Generated Fibonacci series up to {num1}: {fib_series}")
    return fib_series

print(generate_fibonacci_series(10))

#Using comments to guide github copilot
# generate random number of 10 digits

def generate_random_number():
    """Generate a random 10-digit number."""
    num = random.randint(1000000000, 9999999999)
    logging.info(f"Generated random number: {num}")
    return num
print(generate_random_number())
