import random

words = ["apple", "brain", "code"]
word = random.choice(words)

guessed = []
attempts = 6

while attempts > 0:
    print("\nWord:", "".join([c if c in guessed else "_" for c in word]))

    if all(c in guessed for c in word):
        print("You win!")
        break

    letter = input("Guess a letter: ").lower()

    if letter in word:
        if letter not in guessed:
            guessed.append(letter)
            print("Correct!")
        else:
            print("You already guessed that letter.")
    else:
        attempts -= 1
        print("Wrong guess!")
        print("Attempts left:", attempts)

else:
    print("You lose! Word was:", word)
