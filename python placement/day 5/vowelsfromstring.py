s=input("enter a string:")
vowels={ch.lower() for ch in s if ch.lower() in 'aeiou'}
print(vowels)