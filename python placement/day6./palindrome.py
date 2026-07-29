n=input("Enter a word to check if it is palindrome or not: ")
def palindrome(n):
    if str(n) == str(n)[::-1]:
        return True
    else:
        return False

print(palindrome(n))