def is_palindrome_string(number):
    num_str = str(number)
    reversed_str = num_str[::-1]  # Reverse the string using slicing
    return num_str == reversed_str

# Example usage:
num = int(input("Enter a number: "))
if is_palindrome_string(num):
    print(f"{num} is a palindrome number.")
else:
    print(f"{num} is not a palindrome number.")