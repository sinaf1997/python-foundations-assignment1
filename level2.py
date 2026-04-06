def count_vowels(text):
    """
    Function to count vowels in a string
    """
    vowels = "aeiouAEIOU"
    count = 0

    for char in text:
        if char in vowels:
            count += 1

    return count


# Main program
user_input = input("Enter a string: ")
result = count_vowels(user_input)

print("Number of vowels:", result)