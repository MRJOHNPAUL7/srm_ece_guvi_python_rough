input=(input("enter the character"))

if len(input) != 1:

    print(" enter the character:")
elif input.isalpha():
    print(f"'{input}' is an alphabet:")
elif input.isdigit():
    print(f"'{input}' is a digit:")
else:
    print(f"'{input}' is a special symbol:")