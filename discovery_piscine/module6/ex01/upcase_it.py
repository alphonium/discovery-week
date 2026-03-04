#!/usr/bin/env python3

import sys

if len(sys.argv) - 1 == 1: # if user provided arguments (excluding the scripts own name) are greater than 1
    print(sys.argv[1].upper()) # display that argument in uppercase
else:
    print("none") # otherwise display 'none'