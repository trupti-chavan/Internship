#Create a class Player with name.
#Create a class Team that contains multiple players.
#Add a method to display team members.

class Player:
    def __init__(self):
        self.name = None

    def input(self):
        self.name = input("Enter the player name: ")

    def display(self):
        print(f"Player Name: {self.name}")


class Team:
    def __init__(self, players):
        self.player_list = players

    def input_details(self):
        for player in self.player_list:
            player.input()

    def display_members(self):
        print("\n--- Team Members ---")
        for player in self.player_list:
            player.display()


p1 = Player()
p2 = Player()
player_list = [p1, p2]

t1 = Team(player_list)
t1.input_details()
t1.display_members()
