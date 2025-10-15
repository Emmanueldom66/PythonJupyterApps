class Pokemon:
    def __init__(self, name, level, p_type):
        self.name = name
        self.level = level
        self.p_type = p_type

    def attack(self):
        return f"{self.name} attacks with a {self.p_type} move!"

    def level_up(self):
        self.level += 1
        return f"{self.name} leveled up to {self.level}!"
    
if __name__ == '__main__':
    pikachu = Pokemon("Pikachu", 5, "Electric")
    print(pikachu.attack())
    print(pikachu.level_up())