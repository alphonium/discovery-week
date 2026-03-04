Here's a clean solution for `string_are_arrays.py` that meets all the requirements:

```python
#!/usr/bin/env python3
import sys

# Check if exactly one argument was provided (excluding the script name)
if len(sys.argv) != 2:
    print("none")
    sys.exit(0)

# Get the string passed as command-line argument
s = sys.argv[1]

# Count occurrences of 'z'
count_z = s.count('z')

if count_z == 0:
    print("none")
else:
    # Print 'z' count_z times, followed by newline
    print('z' * count_z)
```

### Alternative version using a loop (more explicit, intermediate level):

```python
#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
    sys.exit(0)

input_string = sys.argv[1]
found_any_z = False

for char in input_string:
    if char == 'z':
        print('z', end='')
        found_any_z = True

# Only add newline if we printed at least one 'z'
if found_any_z:
    print()           # newline
else:
    print("none")
```

### Even more explicit (showing you understand strings ~ arrays):

```python
#!/usr/bin/env python3
import sys

# Wrong number of arguments?
if len(sys.argv) != 2:
    print("none")
    sys.exit(0)

text = sys.argv[1]
z_positions = 0

# Treat string like an array of characters
for i in range(len(text)):
    if text[i] == 'z':
        z_positions += 1

if z_positions == 0:
    print("none")
else:
    # Print one 'z' for each occurrence
    for _ in range(z_positions):
        print('z', end='')
    print()  # final newline
```

### Recommended version (clean + efficient):

Use this one — it's clear, concise, and follows Python best practices:

```python
#!/usr/bin/env python3
import sys

if len(sys.argv) != 2:
    print("none")
else:
    z_count = sys.argv[1].count('z')
    if z_count == 0:
        print("none")
    else:
        print('z' * z_count)
```

### How to use it:

```bash
chmod +x string_are_arrays.py

./string_are_arrays.py "hello zaza zebra z"
# Output: zzzz

./string_are_arrays.py "python is fun"
# Output: none

./string_are_arrays.py
# Output: none

./string_are_arrays.py one two
# Output: none

./string_are_arrays.py "zzz"
# Output: zzz
```

Pick whichever style best matches what your course/instructor expects (loop vs string methods).  
Good luck!