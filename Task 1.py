arr = [4, 1, 7, 7, 4, 9]

# Remove duplicates by converting the list to a set
unique_elements = set(arr)

# If there are fewer than two unique elements, return None
if len(unique_elements) < 2:
    second_largest = None
else:
    # Sort the unique elements in descending order and get the second element
    unique_elements = sorted(unique_elements, reverse=True)
    second_largest = unique_elements[1]

print(second_largest)




