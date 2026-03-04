#!/usr/bin/env python3

array = [2, 8, 9, 48, 8, 22, -12, 2]
new_array = []
for num in array:
    if num > 5:
        new_array.append(num + 2) 
deduped_set = set(new_array)
print(array)
#print(new_array)
print(deduped_set)
