
#!/usr/bin/env python3
import sys

if len(sys.argv) != 3 or not sys.argv[1]: # if the number of parameters excluding the script name isn't 2 OR the parameters are empty
    print("none")
else:
    keyword = sys.argv[1] # store the first parameter
    source = sys.argv[2] # store the second parameter
    count = source.count(keyword) # count how many times the keyword appears in the source
    print(count if count > 0 else "none") # display the result or if blank display 'none'




""" ABANDONED VERSION
#!/usr/bin/env python3

import sys

fault = False

try:
    keyword = sys.argv[1]
    source = sys.argv[2]
    count = source.count(keyword)
except IndexError:
    fault = True

if len(sys.argv) != 3 or count == 0 or fault == True or keyword == "": # check conditions
    print("none")
else:
    print(count) """



