from abc import ABC, abstractmethod

# стратегия
class Disc(ABC):
    @abstractmethod
    def calc(self, p):
        pass

class NoDisc(Disc):
    def calc(self, p):
        return p

class SaleDisc(Disc):
    def calc(self, p):
        return p * 0.8

class Shop:
    def __init__(self, d):
        self.d = d

    def set_disc(self, d):
        self.d = d

    def price(self, p):
        return self.d.calc(p)

# цепочка обязанностей
class Courier(ABC):
    def __init__(self):
        self.nxt = None

    def set_next(self, h):
        self.nxt = h

    @abstractmethod
    def send(self, w):
        pass

class Foot(Courier):
    def send(self, w):
        if w <= 5:
            print(w, "кг - пешком")
        elif self.nxt:
            self.nxt.send(w)

class Car(Courier):
    def send(self, w):
        print(w, "кг - машина")


class Iter:
    def __init__(self, lst):
        self.lst = lst
        self.i = 0

    def has_next(self):
        return self.i < len(self.lst)

    def next(self):
        x = self.lst[self.i]
        self.i += 1
        return x


s = Shop(NoDisc())
print(s.price(1000))
s.set_disc(SaleDisc())
print(s.price(1000))

c1 = Foot()
c2 = Car()
c1.set_next(c2)
c1.send(3)
c1.send(15)

it = Iter(["Вась", "Анна", "Вась2"])
while it.has_next():
    print(it.next())