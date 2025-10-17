def is_palindrome(text):
    length = len(text)
    
    for i in range(length // 2):
        if text[i] != text[length - 1 - i]:
            return False  
    
    return True  
user_input = input("Enter a string: ")
if is_palindrome(user_input):
    print("Yes, it is a palindrome.")
else:
    print("No, it is not a palindrome.")
