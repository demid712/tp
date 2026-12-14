from abc import ABC, abstractmethod

# прокси
class Doc(ABC):
    @abstractmethod
    def read(self):
        pass

class RealDoc(Doc):
    def __init__(self, text):
        self.text = text

    def read(self):
        print("текст:", self.text)

class DocProxy(Doc):
    def __init__(self, doc, pwd):
        self.doc = doc
        self.pwd = pwd

    def read(self):
        if self.pwd == "1234":
            self.doc.read()
        else:
            print("доступ запрещен")


# мост
class Effect(ABC):
    @abstractmethod
    def name(self):
        pass

class Fire(Effect):
    def name(self):
        return "огонь"

class Ice(Effect):
    def name(self):
        return "лед"

class Weapon(ABC):
    def __init__(self, ef):
        self.ef = ef

    @abstractmethod
    def hit(self):
        pass

class Sword(Weapon):
    def hit(self):
        print("меч бьет:", self.ef.name())

class Bow(Weapon):
    def hit(self):
        print("лук стреляет:", self.ef.name())


# адаптер
class OldScale:
    def __init__(self, lb):
        self.lb = lb

    def get_lb(self):
        return self.lb

class Scale(ABC):
    @abstractmethod
    def get_kg(self):
        pass

class ScaleAdapter(Scale):
    def __init__(self, old):
        self.old = old

    def get_kg(self):
        return self.old.get_lb() * 0.453


doc = RealDoc("ответы на экзамен")
p1 = DocProxy(doc, "0000")
p2 = DocProxy(doc, "1234")
p1.read()
p2.read()

w1 = Sword(Fire())
w2 = Bow(Ice())
w1.hit()
w2.hit()

old = OldScale(10)
sc = ScaleAdapter(old)
print(sc.get_kg(), "кг")