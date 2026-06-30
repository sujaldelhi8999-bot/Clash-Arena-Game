class Character:
    def __init__(self, name, health, attack_power, defense):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.defense = defense

    def show_details(self):
        print("NAME:", self.name)
        print("HEALTH:", self.health)
        print("ATTACK POWER:", self.attack_power)
        print("DEFENSE:", self.defense)

    def attack(self):
        print(self.name, "attacks")

    def take_damage(self, damage):
        self.health = self.health - damage


class Warrior(Character):
    def attack(self):
        print(self.name, "attacks with sword")


class Mage(Character):
    def attack(self):
        print(self.name, "attacks with magic")


class Archer(Character):
    def attack(self):
        print(self.name, "attacks with arrow")


class BattleEngine:
    def fight(self, player1, player2):
        status = "VALID BATTLE"
        winner = "NOT DECIDED"
        battle_type = "NOT DECIDED"

        if player1.health <= 0:
            status = "BATTLE STATE CORRUPTED"

        elif player2.health <= 0:
            status = "BATTLE STATE CORRUPTED"

        elif player1.attack_power <= 0:
            status = "BATTLE STATE CORRUPTED"

        elif player2.attack_power <= 0:
            status = "BATTLE STATE CORRUPTED"

        elif player1.defense < 0:
            status = "BATTLE STATE CORRUPTED"

        elif player2.defense < 0:
            status = "BATTLE STATE CORRUPTED"

        else:
            print("Player 1:")
            player1.show_details()

            print()

            print("Player 2:")
            player2.show_details()

            print()

            damage1 = player1.attack_power - player2.defense

            if damage1 <= 0:
                damage1 = 1

            player1.attack()
            player2.take_damage(damage1)

            print("Damage given by", player1.name, ":", damage1)
            print(player2.name, "remaining health:", player2.health)

            print()

            damage2 = player2.attack_power - player1.defense

            if damage2 <= 0:
                damage2 = 1

            player2.attack()
            player1.take_damage(damage2)

            print("Damage given by", player2.name, ":", damage2)
            print(player1.name, "remaining health:", player1.health)

            print()

            if player1.health > player2.health:
                winner = player1.name

                if isinstance(player1, Warrior):
                    battle_type = "Physical Battle"

                elif isinstance(player1, Mage):
                    battle_type = "Magic Battle"

                elif isinstance(player1, Archer):
                    battle_type = "Range Battle"

            elif player2.health > player1.health:
                winner = player2.name

                if isinstance(player2, Warrior):
                    battle_type = "Physical Battle"

                elif isinstance(player2, Mage):
                    battle_type = "Magic Battle"

                elif isinstance(player2, Archer):
                    battle_type = "Range Battle"

            else:
                winner = "Draw"
                battle_type = "Draw Battle"

            if winner != "Draw":
                if player1.health == player2.health:
                    status = "BATTLE STATE CORRUPTED"

        print("Status:", status)

        if status == "VALID BATTLE":
            print("Winner:", winner)
            print("Battle Type:", battle_type)


w1 = Warrior("Thor", 100, 30, 5)
m1 = Mage("Merlin", 100, 35, 3)
a1 = Archer("Robin", 100, 25, 4)

battle = BattleEngine()

battle.fight(w1, m1)