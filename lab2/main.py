from abc import ABC, abstractmethod

class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass

class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass

class GameObject:
    def __init__(self, id, name, x, y):
        self.id = id
        self.name = name
        self.x = x
        self.y = y

    def get_id(self):
        return self.id
    def get_name(self):
        return self.name
    def get_x(self):
        return self.x
    def get_y(self):
        return self.y

class Building(GameObject):
    def __init__(self, id, name, x, y, built=False):
        super().__init__(id, name, x, y)
        self.built = built
    def is_built(self):
        return self.built


class Fort(Building, Attacker):
    def __init__(self, id, name, x, y, built, damage):
        super().__init__(id, name, x, y, built)
        self.damage = damage

    def attack(self, unit):
        if self.built:
            unit.receive_damage(self.damage)
            print(f"{self.name} стреляет в {unit.get_name()}, hp цели: {unit.get_hp()}")

class MobileHome(Building, Moveable):
    def move(self, x, y):
        if self.built:
            self.x = x
            self.y = y

class Unit(GameObject):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        self.hp = hp

    def is_alive(self):
        return self.hp > 0

    def get_hp(self):
        return self.hp

    def receive_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

class Archer(Unit, Attacker, Moveable):
    def __init__(self, id, name, x, y, hp, damage):
        super().__init__(id, name, x, y, hp)
        self.damage = damage
    def attack(self, unit):
        if self.is_alive():
            unit.receive_damage(self.damage)
            print(f"{self.name} атакует {unit.get_name()}, hp цели: {unit.get_hp()}")
    def move(self, x, y):
        if self.is_alive():
            self.x = x
            self.y = y

if __name__ == "__main__":
    a1 = Archer(1, "Лучник 1", 0, 0, 100, 20)
    a2 = Archer(2, "Лучник 2", 5, 5, 60, 15)
    fort = Fort(3, "Крепость", 10, 10, True, 40)
    home = MobileHome(4, "Дом", 2, 2, True)
    a1.move(1, 2)
    a1.attack(a2)
    fort.attack(a2)
    print(a2.is_alive())
    home.move(3, 4)
    print(home.get_x(), home.get_y())