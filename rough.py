print(".....Welcome to Treasure Island.....\n"
      ".....Your mission is to find the treasure\n")

def ask_choice(prompt: str, valid_options: tuple[str, ...]):
    normalized_option = tuple(option.lower() for option in valid_options)

    while True:
        choice = input(prompt).strip().lower()
        if choice in normalized_option:
            return choice
        print(f"Please choice one of: {', '.join(normalized_option)}.")


def treasure_hunt():
    choice_1 = ask_choice("Will you go left or right: \n", ('left', 'right'))
    if choice_1 != 'left':
        print("Fall into a hole. Game over.")
        return

    choice_2 = ask_choice("Swim or wait: \n", ("swim", "wait"))
    if choice_2 != 'wait':
        print('Attacked by trout. Game over.')
        return

    choice_3 = ask_choice("Which door will you go through 'Red', 'Blue', 'Yellow': \n", ('Red', 'Blue', 'yellow'))
    if choice_3 == 'yellow':
        print('YOU WIN!!!')
    elif choice_3 == 'red':

        print("Burned by fire. Game over.")
    elif choice_3 == 'blue':
        print('Eaten by beasts. Game over.')
    else:
        print("Game over.")

if __name__ == "__main__":
    treasure_hunt()
    play_again = input("Will like to play again type 'y' or 'n': \n").lower()
    while True:
        if play_again == 'y':
            treasure_hunt()
        else:
            break

