from random import choice

def get_word():
    word = list(choice(["cat","bird","apple"]))
    return word

def display_word(word,guessed_letters):
    result = ""
    for letter in word:
        if letter in guessed_letters:
            result+=letter + " "
        else:
            result+="_ "
    print(result)

def get_guess(guessed_letters,word,lives):
    while True:
        guess = input("Enter a guess: ")
        if len(guess) != 1:
            print("one letter at a time please")
            continue
        else:
            break
    if guess in guessed_letters:
        print("You already guessed this letter")
        display_word(word, guessed_letters)
    elif guess in word:
        print(f"The letter {guess} is in this word")
        guessed_letters.add(guess)
        display_word(word,guessed_letters)
    else:
        lives = lives - 1
        guessed_letters.add(guess)
        display_word(word, guessed_letters)
        print("Wrong guess. Lives remaining: ", lives)
    return lives


def main():
    word = get_word()
    lives = 5
    guessed_letters = set()
    display_word(word,guessed_letters)
    while lives > 0:
        lives = get_guess(guessed_letters, word, lives)
        if all(letter in guessed_letters for letter in word):
            print("Congratulations! You guessed the word!")
            return
    print("You lost!")
    print("The word was", "".join(word))

main()