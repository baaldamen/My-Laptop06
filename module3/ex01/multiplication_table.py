#!/usr/bin/env python3

print("Enter a number")
number = int(input())

multiplier = 0
while multiplier <= 9:
    result = multiplier * number
    print(multiplier, "x", number, "=", result)
    multiplier = multiplier + 1
    