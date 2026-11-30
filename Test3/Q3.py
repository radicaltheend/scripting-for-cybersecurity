def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

print(is_palindrome("Level"))
print(is_palindrome("Never odd or even"))
print(is_palindrome("python"))
print(is_palindrome(""))

"""
True
True
False
True
"""
