input("Heyy! Welcome to the game. Want full details of this game?")
given_number= 1296
print('The name of the game is \'The Divs Squaring Hunt\' So in this a random huge final number is given to you,you need to guess what starting number gets you to your given number.Suppose your given number is 2401. 7*7=49, 49*49= 2401. So 7 is the answer.And this is the game. HINT: The number is btw 1 and 27!                     Now, Lets Start the Game!                                         YOUR NUMBER: 1296 ')
i=1
while True:
    guess=int(input("Guess the number! "))
    guess_one=guess*guess
    print(guess_one)

    sure=input("Hmm,are you sure about your answer? ")
    if sure== "yes":
        print("Ok,then your final answer is ")
        guess_two = guess_one*guess_one
        print(guess_two)
    else:
        print("Ok,then go back and restart again")
        break
    if guess_two==given_number:
        print("Congrats! You succeeded.You won the game.")
        input("By the way, Rate the game out of 10 🥺: ")
        print("Thank you for rating ❤️ !")
        break
    elif i<2:
        print("You are a genious,but genious too need Hints.Here you go.....                      The number is between 1 to 7.Try it out. All the Best! ")
    else:
        print("Alright! Try it out Yourself. All the best.")