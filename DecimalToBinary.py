** start of main.py **

def to_binary(n):
    if n == 0:
        return "0"

    binary = ""
    while n > 0:
        remainder = n % 2
        binary = str(remainder) + binary  # add remainder to the front
        n = n // 2  # divide by 2 for the next step

    return binary


** end of main.py **

