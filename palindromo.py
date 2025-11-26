# input word 
x = input("Enter a word: ")

# check word against it's reverse
if x == x[::-1]:
    print(x, "is a palindrome")
else:
    print(x, "is not a palindrome")
   