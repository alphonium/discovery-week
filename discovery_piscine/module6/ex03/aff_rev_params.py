#!/usr/bin/env python3

import sys

if len(sys.argv) - 1 < 2: # if user provided arguments (excluding the scripts own name) are less than 2
    print("none") # display 'none'
else:
    params = list(sys.argv[1:]) # otherwise put all the user provided arguments in a list
    for param in reversed(params): # reverse the list non destructively
        print(param) # and display each item on a new line