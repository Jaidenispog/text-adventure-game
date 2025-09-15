class Character:
    # Create a character
    def __init__(self, char_name, char_description):
        self.name = char_name
        self.description = char_description
        self.conversation = None

    # Describe this character
    def describe(self):
        print(f"{self.name} is here!")
        print(self.description)

    # Set what this character will say when talked to
    def set_conversation(self, conversation):
        self.conversation = conversation

    # Talk to this character
    def talk(self):
        if self.conversation is not None:
            print(f"[{self.name} says]: {self.conversation}")
        else:
            print(f"{self.name} doesn't want to talk to you")

    # Fight with this character
    def fight(self, combat_item):
        print(f"{self.name} doesn't want to fight with you")
        return True


class Enemy(Character):
    def __init__(self, char_name, char_description):
        super().__init__(char_name, char_description)
        self.weakness = None

    def set_weakness(self, weakness):
        self.weakness = weakness

    def get_weakness(self):
        return self.weakness

    def fight(self, combat_item):
        if combat_item == self.weakness:
            print(f"You fend {self.name} off with {combat_item}!")
            return True
        else:
            print(f"{self.name} has defeated you... They stole all your money!")
            return False


class Shopkeeper(Character):
    def __init__(self, char_name, char_description):
        super().__init__(char_name, char_description)
        self.items_for_sale = {}

    def add_item(self, item, price):
        self.items_for_sale[item] = price

    def show_items(self):
        if not self.items_for_sale:
            print(f"{self.name} has nothing for sale right now.")
        else:
            print(f"{self.name} has the following items for sale:")
            for item, price in self.items_for_sale.items():
                print(f"- {item}: ${price}")

    def sell_item(self, item, player_money, inventory):
        if item in self.items_for_sale:
            price = self.items_for_sale[item]
            if player_money >= price:
                inventory.append(item)
                player_money -= price
                print(f"You bought {item} for ${price}.")
                return player_money
            else:
                print("You don't have enough money!")
                return player_money
        else:
            print("That item is not for sale.")
            return player_money
