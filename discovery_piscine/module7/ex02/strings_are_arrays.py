#!/usr/bin/env python3

import sys

if len(sys.argv) != 2 : # if user provided arguments are different from 1 (excluding the file name)
    print("none") # display 'none'
else:
    z_occur = sys.argv[1].count("z") # check the first user parameter and count how many times 'z' occurs
    if z_occur == 0: # if no occurrences of 'z'
        print("none") # display 'none'
    else: 
        print("z" * z_occur) # otherwise display a 'z' character for every occurence