import random

play_again = "y" ## Reset play_again variable to "y" to start the game loop

while play_again == "y": ## Start of the main game loop
    ## Initialize Variables
    tries = 0
    won = False ## Reset won variable to False at the start of each game

    mode = input("Choose a Mode: Easy (1) or Hard (2): ") ## Prompt user to select a mode
    while mode != "1" and mode != "2": ## Validate user input for mode selection
        print("Invalid input. Please select 1 or 2.")
        mode = input("Choose a Mode: Easy (1) or Hard (2): ")

    if mode == "1": ## Easy Mode Maximum number is 20
        max_number = 20
    else: ## Hard Mode Maximum number is 50
        max_number = 50

    secret = random.randint(1, max_number) ## Generate a random secret number based on the selected mode
    print(f"Guess a number between 1 and {max_number}.") ## Prompt user to guess a number within the range
    print(secret)  ## DEBUGGING LINE: only for display

    while tries < 5: ## Loop for user to guess the number, maximum of 5 tries
        guess = int(input("Your guess: ")) ## Prompt user for their guess
        tries = tries + 1

        if guess == secret: ## Check if the user's guess is correct
            print(f"You got it in {tries} tries!")
            won = True ## Set won variable to True if the user guesses correctly
            break ## Exit the guessing loop if the user wins
        elif guess > secret:
            print("Your guess was too high.")
        else:
            print("Your guess was too low.")

        print(f"You have {5 - tries} tries left.") ## Inform user of remaining tries

    if not won: ## If the user did not guess correctly within 5 tries
        print(f"You lose! The number was {secret}.") ## Reveal the secret number

    play_again = input("Do you want to play again? (y/n): ") ## Prompt user to play again
    while play_again != "y" and play_again != "n": ## Validate user input for playing again
        print("Invalid input. Please select y or n.")
        play_again = input("Do you want to play again? (y/n): ")

print("Thank you for playing!") ## Thank the user for playing