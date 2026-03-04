#!/usr/bin/env python3

import sys

if len(sys.argv) > 1: # if user provided arguments are greater than 1
    parameters = sys.argv[1:] # store the parameters in a list
    print(f"parameters {len(parameters)}")
    for param in parameters: # iterate through the list items
        print(f"{param}: {len(param)}") # display the items and their length
else:
    print("none") # otherwise display 'none'