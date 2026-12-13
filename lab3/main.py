from abc import ABC, abstractmethod


# singleton
class Config:
    _instance = None

    def __init__(self):
        self.lang = "ru"

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance


# factory method
class Notification(ABC):
    @abstractmethod
    def send(self, text):
        pass


class SmsNotification(Notification):
    def send(self, text):
        print(f"SMS: {text}")


class EmailNotification(Notification):
    def send(self, text):
        print(f"Email: {text}")


class NotificationFactory(ABC):
    @abstractmethod
    def create(self):
        pass

    def notify(self, text):
        n = self.create()
        n.send(text)


class SmsFactory(NotificationFactory):
    def create(self):
        return SmsNotification()


class EmailFactory(NotificationFactory):
    def create(self):
        return EmailNotification()


# absract factory
class Chair(ABC):
    @abstractmethod
    def info(self):
        pass


class Table(ABC):
    @abstractmethod
    def info(self):
        pass


class WoodChair(Chair):
    def info(self):
        print("деревянный стул")


class MetalChair(Chair):
    def info(self):
        print("металлический стул")


class WoodTable(Table):
    def info(self):
        print("деревянный стол")


class MetalTable(Table):
    def info(self):
        print("металлический стол")


class FurnitureFactory(ABC):
    @abstractmethod
    def create_chair(self):
        pass

    @abstractmethod
    def create_table(self):
        pass


class WoodFactory(FurnitureFactory):
    def create_chair(self):
        return WoodChair()

    def create_table(self):
        return WoodTable()


class MetalFactory(FurnitureFactory):
    def create_chair(self):
        return MetalChair()

    def create_table(self):
        return MetalTable()


class Room:
    def __init__(self, factory):
        self.chair = factory.create_chair()
        self.table = factory.create_table()

    def show(self):
        self.chair.info()
        self.table.info()


# builder
class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.ssd = None

    def __str__(self):
        return f"PC: {self.cpu}, {self.ram}, {self.ssd}"


class ComputerBuilder(ABC):
    @abstractmethod
    def set_cpu(self):
        pass

    @abstractmethod
    def set_ram(self):
        pass

    @abstractmethod
    def set_ssd(self):
        pass

    @abstractmethod
    def get_result(self):
        pass


class OfficePCBuilder(ComputerBuilder):
    def __init__(self):
        self.pc = Computer()

    def set_cpu(self):
        self.pc.cpu = "i5"

    def set_ram(self):
        self.pc.ram = "16GB"

    def set_ssd(self):
        self.pc.ssd = "512GB"

    def get_result(self):
        return self.pc


class Director:
    def __init__(self, builder):
        self.builder = builder

    def build(self):
        self.builder.set_cpu()
        self.builder.set_ram()
        self.builder.set_ssd()


if __name__ == "__main__":
    c1 = Config.get_instance()
    c2 = Config.get_instance()
    c1.lang = "en"
    print(c1 is c2, c2.lang)

    SmsFactory().notify("код 1234")
    EmailFactory().notify("привет")

    Room(WoodFactory()).show()
    Room(MetalFactory()).show()

    b = OfficePCBuilder()
    d = Director(b)
    d.build()
    print(b.get_result())