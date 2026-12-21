import random

def choose_mode(): ## Choose Mode input | Also stores the set Max Number through Return
    mode = input("Choose a Mode: Easy (1) or Hard (2): ")
    while mode != "1" and mode != "2": ## Repeats if invalid
        print("Invalid input. Please select 1 or 2.")
        mode = input("Choose a Mode: Easy (1) or Hard (2): ")

    if mode == "1":
        return 20 ## sets max number for EASY
    else:
        return 50 ## sets max number for HARD

def get_guess(max_number): ## Gets guess from user 
    text = input("Your guess: ")
    while not text.isdigit() or int(text) < 1 or int(text) > max_number: ## Repeats if not text or n > Max Number
        print(f"Please type a whole number from 1 to {max_number}")
        text = input("Your guess: ")
    return int(text)

def play_round(max_number): ## Starts the round
    secret = random.randint(1, max_number)
    print(f"Guess a number from 1 and {max_number}.") ## Start of the game (Terminal)
    print(secret) ## Debug Line: delete when done
    tries = 0

    while tries < 5:
        guess = get_guess(max_number)
        tries = tries + 1

        if guess == secret:
            print(f"You got it in {tries} tries!")
            return True
        elif guess > secret:
            print("Your guess was too high.")
        else:
            print("Your guess was too low.")

        print(f"You have {5 - tries} left")

    print(f"You lose! The number was {secret}.")
    return False

def ask_play_again():
    answer = input("Do you want to play again? (y/n): ")
    while answer != "y" and answer != "n":
        print("Invalid input. Please select either y or n.")
        answer = input("Do you want to play again? (y/n?): ")
    return answer == "y"

def show_score(wins, losses):
    print(f"Wins: {wins}, Losses: {losses}")

def main():
    playing = True
    wins = 0
    losses = 0
    while playing:
        max_number = choose_mode()
        won = play_round(max_number)
        if won:
            print("Nice work, Wizard!")
            wins = wins + 1
        else:
            losses = losses + 1
        playing = ask_play_again()
    print("Thank you for playing!")
    show_score(wins, losses)

main()