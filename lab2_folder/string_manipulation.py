user_input = input("How is today's weather?: ")
# Convert the input string to uppercase
user_input_upper = user_input.upper()
# Convert the input string to title case
user_input_title = user_input.title()
# Reverse the input string
reverse_string = user_input[::-1]
# Count the number of vowels in the input string
user_input_lower = user_input.lower()
vowel_count = sum(1 for char in user_input_lower if char in 'aeiou')
# Replace spaces with hyphens in the input string
user_input_hyphenated = user_input.replace(" ", "-")
# Print the results
print("Uppercase:", user_input_upper)
print("Title Case:", user_input_title)
print("Reversed String:", reverse_string)
print("Number of Vowels:", vowel_count)
print("Hyphenated String:", user_input_hyphenated)