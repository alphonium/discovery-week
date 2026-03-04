#!/usr/bin/env python3

import sys



if len(sys.argv) != 3 or not sys.argv[1]: # Check if there are exactly 3 arguments (script name + 2 parameters)
    print("none")
    
else:
    num1 = int(sys.argv[1]) # store first number as integer
    num2 = int(sys.argv[2]) # store second number as integer
    if num1 > num2: # check if the first number is smaller
        print("First number must be smaller than the second")
    else:
        num_array = list(range(num1, num2 +1)) # create the array from the first to second number inclusive       
        print(num_array)