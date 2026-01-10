# ### Number Data Type Questions:

# 1. Create a program that takes a float number as input and rounds it to 2 decimal places.
x = float(input("Enter a number: "))
print(round(x, 2))

# 2. Write a Python file that asks for three numbers and outputs the largest and smallest.
first = int(input("Enter a number: "))
second = int(input("Enter another number: "))
third = int(input("Enter a third number: "))
print(f"Largest: {max(first, second, third)} and Smallest: {min(first, second, third)}")

# 3. Create a program that converts kilometers to meters and centimeters.
km = int(input("Enter a number: "))
print(km * 1000)
print(km * 1000 * 100)

# 4. Write a program that takes two numbers and prints out the result of integer division and theremainder.
a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
print(a // b)
print(a % b)

# 5. Make a program that converts a given Celsius temperature to Fahrenheit.
celcius = int(input("Enter a number: "))
fahrenheit = (celcius * 1.8) + 32
print(fahrenheit)

# 6. Create a program that accepts a number and returns the last digit of that number.
number = int(input("Enter a number: "))
print(abs(number) % 10)

# 7. Create a program that takes a number and checks if it’s even or not.
check = int(input("Enter a number: "))
if check % 2 == 0:
    print(check, "is an even number")
else:
    print(check, "is an odd number")


# ### String Questions:
#
# 1. Create a program to ask name and year of birth from user and tell them their age.
name = input("Enter your name: ")
birth_year = int(input("Enter your birth year: "))
print(f"Your name is {name} and your age is {2026 - birth_year}")

# 2. Extract car names from this text:
txt = 'LMaasleitbtui'
car1 = ""
car2 = ""
leng = len(txt)
for i in range(leng):
    if i % 2 == 0:
        car1 += txt[i]
    else:
        car2 += txt[i]
print(car1, car2)

# 3. Write a Python program to:
#    - Take a string input from the user.
#    - Print the length of the string.
#    - Convert the string to uppercase and lowercase.
s = input("enter a string: ")
print(len(s))
print(s.upper())
print(s.lower())


# 4. Write a Python program to check if a given string is `palindrome` or not.
#
# > What is a Palindrome String? A string is called a palindrome if the reverse of the string is the same as the original one. Example: “madam”, “racecar”, “12321”.
xs = input("enter a string: ")
print(xs == xs[::1])


# 5. Write a program that counts the number of vowels and consonants in a given string.
xsx = input("enter text: ").lower()
vowels = "aeiou"
v = 0
c = 0
for i in xsx:
    if i.isalpha():
        if i in vowels:
            v += 1
        else:
            c += 1
print(v)
print(c)
# 6. Write a Python program to check if one string contains another.
sm = input("enter first string: ")
sn = input("enter second string: ")
print(sn in sm)


# 7. Ask the user to input a sentence and a word to replace. Replace that word with another word provided by the user.
# Example:
#    - Input sentence: "I love apples."
#    - Replace: "apples"
#    - With: "oranges"
#    - Output: "I love oranges."
text = input("Enter full text: ")
old = input("Replace text: ")
new = input("With text: ")
print(text.replace(old, new))


# 8. Write a program that asks the user for a string and prints the first and last characters of the string.
s = input()
print(s[0])
print(s[-1])


# 9. Ask the user for a string and print the reversed version of it.
s = input()
print(s[::-1])


# 10. Write a program that asks the user for a sentence and prints the number of words in it.
s = input()
print(len(s.split()))


# 11. Write a program to check if a string contains any digits.
s = input("enter: ")
for i in s:
    if i.isdigit():
        print(True)



# 12. Write a program that takes a list of words and joins them into a single string, separated by a character (e.g., `-` or `,`).
words = input().split()
print(",".join(words))

# 13. Ask the user for a string and remove all spaces from it.
s = input()
print(s.replace(" ", ""))


# 14. Write a program to ask for two strings and check if they are equal or not.
a = input()
b = input()
print(a == b)

# 15. Ask the user for a sentence and create an acronym from the first letters of each word.
#     Example:
#     - Input: "World Health Organization"
#     - Output: "WHO"
s = input().split()
result = ""
for i in s:
    result += i[0]
print(result)

# 16. Write a program that asks the user for a string and a character, then removes all occurrences of that character from the string.
s = input()
ch = input()
print(s.replace(ch, ""))

# 17. Ask the user for a string and replace all the vowels with a symbol (e.g., `*`).
s = input()
for v in "aeiouAEIOU":
    s = s.replace(v, "*")
print(s)


# 18. Write a program that checks if a string starts with one word and ends with another.
#     Example:
#     - Input: "Python is fun!"
#     - Starts with: "Python"
#     - Ends with: "fun!"
text = input()
start = input()
end = input()
print(text.startswith(start) and text.endswith(end))

# ### Boolean Data Type Questions:
# 1. Write a program that accepts a username and password and checks if both are not empty.
username = input("Enter your username: ")
password = input("Enter your password: ")
print(username != "" and password != "")

# 2. Create a program that checks if two numbers are equal and outputs a message if they are.
a = int(input())
b = int(input())
print(a == b)

# 3. Write a program that checks if a number is positive and even.
n = int(input())
print(n > 0 and n % 2 == 0)

# 4. Write a program that takes three numbers and checks if all of them are different.
a = int(input())
b = int(input())
c = int(input())
print(a != b and b != c and a != c)

# 5. Create a program that accepts two strings and checks if they have the same length.
a = input()
b = input()
print(len(a) == len(b))

# 6 Create a program that accepts a number and checks if it’s divisible by both 3 and 5.
n = int(input())
print(n % 3 == 0 and n % 5 == 0)

# 7 Write a program that checks if the sum of two numbers is greater than 50.8. Create a program that checks if a given number is between 10 and 20 (inclusive)
n = int(input())
print(10 <= n <= 20)
#hbaf;