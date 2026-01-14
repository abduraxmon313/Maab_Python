# **1.** Return uncommon elements of lists. Order of elements does not matter.


#
# input:
#     list1 = [1, 1, 2]
#     list2 = [2, 3, 4]
# output: [1, 1, 3, 4]

# input:
#     list1 = [1, 2, 3]
#     list2 = [4, 5, 6]
# output: [1, 2, 3, 4, 5, 6]

# # input:
# list1 = [1, 1, 2, 3, 4, 2]
# list2 = [1, 3, 4, 5]
# # output: [2, 2, 5]
# def uncommon(list1, list2):
#     result = []
#     for i in list1:
#         if i not in list2:
#             result.append(i)
#
#     for i in list2:
#         if i not in list1:
#             result.append(i)
#     print(result)
# uncommon(list1,list2)
# **2.** Print the square of each number which is less than `n` on a separate line.
# input: n = 5
# output:
#     1
#     4
#     9
#     16
# n = 5
# for i in range(1,n):
#     print(i*i)

#
# **3.** `txt` nomli string saqlovchi o'zgaruvchi berilgan.
# `txt`dagi har uchinchi belgidan keyin pastgi chiziqcha (underscore) qo'yilsin.
# Agar belgi unli harf yoki orqasidan ostki chiziqcha qo'yilgan harf bo'lsa,
# ostki chiziqcha keyingi harfdan keyin qo'yilsin.
# Agar belgi satrdagi oxirgi belgi bo'lsa chiziqcha qo'yilmasin.
#
#
# input: hello
# output: hel_lo
#
#
#
# input: assalom
# output: ass_alom
#
#
#
# input: abcabcdabcdeabcdefabcdefg
# output: abc_abcd_abcdeab_cdef_abcdefg
# def format_text(txt):
#     result = ""
#     count = 0
#
#     for i in range(len(txt)):
#         result += txt[i]
#         count += 1
#
#         if count == 3 and i != len(txt) - 1:
#             result += "_"
#             count = 0
#
#     return result



# **4. Number Guessing Game**
# Create a simple number guessing game.
# - The computer randomly selects a number between 1 and 100.
# - If the guess is high, print "Too high!".
# - If the guess is low, print "Too low!".
# - If they guess correctly, print "You guessed it right!" and exit the loop.
# - The player has 10 attempts to guess it. If the player can not find the correct number in 10 attempts, print "You lost. Want to play again? ".
# - If the player types one of 'Y', 'YES', 'y', 'yes', 'ok' then start the game from the beginning.
#
#
# > Hint: Use Python’s `random.randint()` to generate the number.
# import random
# while True:
#     number = random.randint(1,100)
#     attemps = 10
#
#     while attemps > 0:
#         person = int(input("Enter number which laptop thinks: "))
#
#         if person > number:
#             print("too high")
#         elif person < number:
#             print("too low")
#         else:
#             print("you right")
#             break
#         attemps -= 1
#
#     if attemps == 0:
#         print("you lost")
#     again = input("play again?: ")
#     if again.lower() not in ["y", "yes", "ok"]:
#         break
#



# **5. Password Checker**
# Task: Create a simple password checker.
# - Ask the user to enter a password.
# - If the password is shorter than 8 characters, print "Password is too short."
# - If the password doesn’t contain at least one uppercase letter, print "Password must contain an uppercase letter.".
# - If the password meets both criteria, print "Password is strong."

# password = input("Enter password: ")
#
# if len(password) < 8:
#     print("Password is too short.")
# elif not any(c.isupper() for c in password):
#     print("Password must contain an uppercase letter.")
# else:
#     print("Password is strong.")

# **6. Prime Numbers**
# Task: Write a Python program that prints all prime numbers between 1 and 100.
#
# > A prime number is a number greater than 1 that is not divisible by any number other than 1 and itself. Use nested loops to check divisibility.
# for num in range(2, 101):
#     is_prime = True
#     for i in range(2, num):
#         if num % i == 0:
#             is_prime = False
#             break
#
#     if is_prime:
#         print(num)

# ### Bonus Challenge
# Task: Create a simple text-based Rock, Paper, Scissors game where the player plays against the computer.
# - The computer randomly chooses `rock`, `paper`, or `scissors` using `random.choice()`.
# - The player enters their choice.
# - Display the winner and keep track of scores for the player and the computer.
# - First to 5 points wins the match.
import random
# import random
#
# choices = ["rock", "paper", "scissors"]
# player = 0
# computer = 0
#
# while player < 5 and computer < 5:
#     user = input("rock/paper/scissors: ").lower()
#     comp = random.choice(choices)
#
#     print("Computer:", comp)
#
#     if user == comp:
#         print("Draw")
#     elif (user == "rock" and comp == "scissors") or \
#          (user == "paper" and comp == "rock") or \
#          (user == "scissors" and comp == "paper"):
#         print("You win!")
#         player += 1
#     else:
#         print("Computer wins!")
#         computer += 1
#
#     print("Score:", player, "-", computer)
#
# print("Game Over")
