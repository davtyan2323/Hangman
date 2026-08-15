import random
from hangman import logo, stages, word_list

chosen_word = random.choice(word_list)
health = 6

display = []
for _ in range(len(chosen_word)):
    display.append("_")

print(logo)

game_should_continue = True
while game_should_continue:
    guess = input("gushakir tary ").lower()

    if guess in display:
        print(f"Duq gushakel eq bary {guess}")

    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter == guess:
            display[position] = letter

    if guess not in chosen_word:
        print(f"Duq gushakel eq {guess}, ays tary chka bari mej. Duq korcreciq 1 kyanq")
        health -= 1
        if health == 0:
            game_should_continue = False
            print("Duq partveciq ):")

    print(' '.join(display))
    print(stages[health])

    if "_" not in display:
        game_should_continue = False
        print("Duq haxtexiq (:)")