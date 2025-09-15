from room import Room
from character import Character, Enemy, Shopkeeper

# --- Create rooms (mall shops) ---
food_court = Room("Food Court")
food_court.set_description("The smell of fried chicken and noodles fills the air.")

clothing_store = Room("Clothing Store")
clothing_store.set_description("Stylish clothes line the racks.")

electronics_store = Room("Electronics Store")
electronics_store.set_description("Phones, laptops, and gadgets everywhere.")

bookstore = Room("Bookstore")
bookstore.set_description("Quiet and cozy, with shelves of books.")

# --- Link rooms like a mall map ---
food_court.link_room(clothing_store, "east")
clothing_store.link_room(food_court, "west")

clothing_store.link_room(electronics_store, "north")
electronics_store.link_room(clothing_store, "south")

electronics_store.link_room(bookstore, "east")
bookstore.link_room(electronics_store, "west")

# --- Add shopkeepers ---
chef = Shopkeeper("Chef Tony", "A friendly food court chef.")
chef.set_conversation("Hungry? I've got the best noodles in town!")
chef.add_item("noodles", 5)
chef.add_item("soda", 2)
food_court.set_character(chef)

clerk = Shopkeeper("Mia", "A trendy clothing store clerk.")
clerk.set_conversation("New season, new styles!")
clerk.add_item("jacket", 20)
clerk.add_item("sneakers", 30)
clothing_store.set_character(clerk)

tech_guy = Shopkeeper("Leo", "A geeky tech guy with glasses.")
tech_guy.set_conversation("Looking for the latest gadgets?")
tech_guy.add_item("headphones", 15)
tech_guy.add_item("phone charger", 10)
electronics_store.set_character(tech_guy)

# --- Add an enemy (thief) ---
thief = Enemy("Sneaky Pete", "A mall thief eyeing your shopping bags.")
thief.set_conversation("Hand over your stuff!")
thief.set_weakness("jacket")  # Example: defend with jacket
bookstore.set_character(thief)

# --- Game setup ---
current_room = food_court
inventory = []
money = 50  # starting money

def normalize_direction(cmd: str):
    cmd = cmd.strip().lower()
    tokens = cmd.split()

    single = {
        "n": "north", "s": "south", "e": "east", "w": "west",
        "north": "north", "south": "south", "east": "east", "west": "west"
    }
    if len(tokens) == 1 and tokens[0] in single:
        return single[tokens[0]]

    if len(tokens) >= 2 and tokens[0] in {"go", "move", "m"} and tokens[1] in single:
        return single[tokens[1]]

    return None

# --- Game loop ---
while True:
    print("\n" + "=" * 40)
    current_room.describe()
    print(f"Money: ${money}")
    print(f"Inventory: {inventory}")

    inhabitant = current_room.get_character()
    if inhabitant:
        inhabitant.describe()

    command = input("\nWhat do you want to do? "
                    "(n/s/e/w, talk, buy <item>, fight, exit)\n>> ").strip().lower()

    if command == "exit":
        print("Thanks for shopping at the mall!")
        break

    # Handle movement
    direction = normalize_direction(command)
    if direction:
        current_room = current_room.move(direction)
        continue

    # Talk
    if command == "talk":
        if inhabitant:
            inhabitant.talk()
            if isinstance(inhabitant, Shopkeeper):
                inhabitant.show_items()
        else:
            print("No one is here to talk to.")

    # Buy items
    elif command.startswith("buy "):
        if isinstance(inhabitant, Shopkeeper):
            item_to_buy = command.split(" ", 1)[1]
            money = inhabitant.sell_item(item_to_buy, money, inventory)
        else:
            print("This is not a shop.")

    # Fight thieves
    elif command == "fight":
        if isinstance(inhabitant, Enemy):
            fight_with = input("What will you fight with?\n>> ").lower()
            if fight_with in inventory:
                if inhabitant.fight(fight_with):
                    print(f"You defeated {inhabitant.name}!")
                    current_room.set_character(None)
                    print("🎉 Congratulations, you saved your shopping bags! You win!")
                    break
                else:
                    print("Game Over!")
                    break
            else:
                print("You don't have that item!")
        else:
            print("There's no one hostile here.")

    else:
        print("I don't understand that command.")
