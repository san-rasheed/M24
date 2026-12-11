'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

print("Hello World")
secret = 34
attempt = 1

while(attempt<=5):
    guess = int(input("Enter your guess: "))
    attempt=attempt+1
    if guess==secret:
        print("Correct!")
    else:
        print("Wrong")
