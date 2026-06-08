# Hangman Game

A simple text-based Hangman game built using Python.

## Description

In this game, the computer randomly selects a word from a predefined list. The player must guess the word one letter at a time. The player has 6 lives, and each incorrect guess reduces one life. The game ends when the player either guesses the complete word or runs out of lives.

## Features

* Random word selection
* Letter-by-letter guessing
* 6 lives system
* Win and lose conditions
* Input validation
* Console-based gameplay

## Technologies Used

* Python
* Random Module

## How to Run

1. Open a terminal in the project folder.
2. Run the following command:

```bash
python hangman.py
```

3. Enter one letter at a time and try to guess the hidden word.

## Rules

* Enter only one alphabet letter at a time.
* Correct guesses reveal letters in the word.
* Incorrect guesses reduce one life.
* You win by revealing all letters.
* You lose when all 6 lives are used.

## Project Structure

```text
Hangman_Game/
│
├── hangman.py
└── README.md
```

## Author

Adil Khan
