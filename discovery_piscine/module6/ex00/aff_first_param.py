#!/usr/bin/env python3

import sys

if len(sys.argv) > 1: # if user provided arguments are greater than 1
    print(sys.argv[1]) # display that argument
else:
    print("none") # otherwise display 'none'