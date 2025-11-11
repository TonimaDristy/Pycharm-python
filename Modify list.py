num_list = list(map(int, input("Enter a list of integers separated by spaces: ").split()))

num_list = list(set(num_list))            # Remove duplicates
num_list.sort(reverse=True)               # Sort descending
num_list = [num for num in num_list if num % 3 != 0]  # Remove multiples of 3

print("Modified List:", num_list)

