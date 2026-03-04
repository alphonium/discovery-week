#!/usr/bin/env python3

# Initialise the outer counter for the multiplication table rows (0 to 10)
count1 = 0

# Outer loop: controls which number's multiplication table is being printing
while count1 <= 10:
    
    # Reset inner counter for each new row
    count2 = 0
    
    # Print the header for current row
    # :2 means minimum 2 characters wide, right-aligned
    print(f"Table of {count1:2}: ", end="")
    
    # Inner loop: multiplies count1 by 0 through 10
    while count2 <= 10:
        # Calculate product and print it right-aligned in 3 spaces
        print(f"{count1 * count2:3}", end=" ")
        
        # Increment the column counter
        count2 += 1
    
    # After finishing one complete row (inner loop), move to next line
    print()                 # prints a newline
    
    # Move to the next number (next row)
    count1 += 1


