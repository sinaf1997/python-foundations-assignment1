def reverse_string(text):
    """
    Function to reverse a given string
    """
    return text[::-1]


# Main program
user_input = input("Enter a string: ")
result = reverse_string(user_input)

print("Reversed string:", result)