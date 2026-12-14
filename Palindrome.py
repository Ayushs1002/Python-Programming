def is_palindrome(text):
    text = text.lower()

    return text == text[::-1]


word = "madam"

if is_palindrome(word):
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")
