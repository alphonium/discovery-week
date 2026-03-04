#!/usr/bin/env python3

user_input = float(input("Give me a number: "))
if isinstance(user_input, float) and not user_input.is_integer():
    print("This number is a decimal")
elif isinstance(user_input, float) and user_input.is_integer():
    print("This number is an integer")