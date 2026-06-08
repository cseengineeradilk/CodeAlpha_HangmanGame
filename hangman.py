import random

words = ["python", "apple", "tiger", "chair", "music"]

secret_word = random.choice(words)

display = []

for letter in secret_word:
    display.append("_")

print("Welcome to Hangman!")

lives = 6
game_over = False

while not game_over:

    print("\nCurrent Word:")
    print(" ".join(display))

    guess = input("Enter a letter: ").lower()

    if len(guess) != 1:
        print("Please enter only one letter.")
        continue
    if not guess.isalpha():
        print("Please enter a letter only.")
        continue

    for position in range(len(secret_word)):

        if secret_word[position] == guess:
            display[position] = guess

    if guess not in secret_word:
        lives -= 1
        print("Wrong Guess!")
        print("Lives Left:", lives)

    print(" ".join(display))

    if "_" not in display:
        print("You Win!")
        game_over = True

    if lives == 0:
        print("Game Over!")
        print("The word was:", secret_word)
        game_over = True