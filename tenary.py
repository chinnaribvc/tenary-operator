# List Comprehension
squares_list = [i**2 for i in range(1, 11)]
print("List of Squares:", squares_list)

# Set Comprehension
squares_set = {i**2 for i in range(1, 11)}
print("Set of Unique Squares:", squares_set)

# Dictionary Comprehension
squares_dict = {i: i**2 for i in range(1, 11)}
print("Dictionary:", squares_dict)