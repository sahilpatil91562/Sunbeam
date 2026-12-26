class Player:
    def __init__(self, name):
        self.name = name


class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display_players(self):
        for player in self.players:
            print("Player Name:", player.name)

p1 = Player("Sahil")
p2 = Player("Rahul")
p3 = Player("Amit")

t = Team()

t.add_player(p1)
t.add_player(p2)
t.add_player(p3)

t.display_players()