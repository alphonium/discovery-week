#!/usr/bin/env python3

import sys

if len(sys.argv) > 1: # if user provided arguments are greater than 1
    param_input = sys.argv[1] # store the parameter
    user_input = input("What was the parameter? ") # store user input
    if param_input == user_input: # compare the two
        print("Good job!")
    else:
        print("Nope, sorry...") 
else:
    print("none") # otherwise display 'none'