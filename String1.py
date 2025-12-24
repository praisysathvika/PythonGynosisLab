def count_chars(s):
    vowels = consonants = special = 0
    for char in s:
        if char.isalpha():
            if char.lower() in 'aeiou':
                vowels += 1
            else:
                consonants += 1
        elif not char.isdigit() and not char.isspace():
            special += 1
    return vowels, consonants, special

# Example usage
s = "Hello, World! 123"
v, c, sp = count_chars(s)
print(f"Vowels: {v}, Consonants: {c}, Special: {sp}")