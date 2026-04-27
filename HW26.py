# TASK 1!
user_num = int(input("Enter a number: "))
odd_numbers = [x for x in range(user_num) if x % 2 != 0]
even_numbers = [x for x in range(user_num) if x % 2 == 0]

print(f"Odd numbers under {user_num}: {odd_numbers}")
print(f"Even numbers under {user_num}: {even_numbers}")

# TASK 2!
fruits = ['apple', 'banana', 'cherry', 'dragonfruit', 'elderberry']
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print(f"Original fruits: {fruits}")
print(f"Capitalized fruits: {capitalized_fruits}")