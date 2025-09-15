class Room:
    def __init__(self, room_name):
        self.name = room_name
        self.description = None
        self.linked_rooms = {}
        self.character = None

    def set_description(self, room_description):
        self.description = room_description

    def link_room(self, room_to_link, direction):
        self.linked_rooms[direction] = room_to_link

    def set_character(self, character):
        self.character = character

    def get_character(self):
        return self.character

    def describe(self):
        print(f"\nYou are in the {self.name}.")
        print(self.description)
        print("-" * 20)
        for direction in self.linked_rooms:
            print(f"{self.linked_rooms[direction].name} is {direction}.")

    def move(self, direction):
        if direction in self.linked_rooms:
            return self.linked_rooms[direction]
        else:
            print("You can't go that way.")
            return self
