def start():
    print("You are in a dark room. There is a door to your left and right.")
    choice = input("Which door do you choose? (left/right) ")
    if choice == "left":
        left_room()
    elif choice == "right":
        right_room()
    else:
        print("Invalid choice. Try again.")
        start()
def left_room():
    print("You enter the left room and find a treasure chest.")
    choice = input("Do you open it? (yes/no) ")
    if choice == "yes":
        print("You found a pile of gold! You win!")
    elif choice == "no":
        print("You leave the treasure chest and exit the room. You are back at the start.")
        start()
    else:
        print("Invalid choice. Try again.")
        left_room()
def right_room():
    print("You enter the right room and encounter a dragon.")
    choice = input("Do you fight it? (yes/no) ")
    if choice == "yes":
        print("The dragon defeats you. Game over.")
    elif choice == "no":
        print("You run away and exit the room. You are back at the start.")
        start()
    else:
        print("Invalid choice. Try again.")
        right_room()
# Start the game
start()
