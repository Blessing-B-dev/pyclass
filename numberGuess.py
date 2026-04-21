import random
def randomGuess(a, b):
    playerName = input("Enter your name: ")
    print(f"Hello {playerName}")
    maxAttempts = 5
    currAttempt = 0
    score = 0
    randomNumber = random.randint(a, b)
    print(f"randomNumber: {randomNumber}")

    for n in range(maxAttempts):
        userGuess = int(input("your guess: "))
        if userGuess > randomNumber:
            currAttempt += 1
            score += 10
            print("your guess is too high, go lower")
            print(f"attempts: {currAttempt}/{maxAttempts}, {maxAttempts - currAttempt} attempts left")
        elif userGuess < randomNumber:
            currAttempt += 1
            print("your guess is too low, go higher")
            print(f"attempts: {currAttempt}/{maxAttempts}, {maxAttempts - currAttempt} attempts left")
        elif userGuess == randomNumber:
            print("you guessed correctly, two doughnuts for you 😋")
            return "game over, you won! 🎉"
    if score == 0 and playerName != "Daniel":
        print("you LOSE, SUCKER 🤣😆😂")
    else: return "you win, Daniel 🎉"

    return "Game over 😎" 
print(randomGuess(4, 8))