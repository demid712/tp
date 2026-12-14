from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship, declarative_base, sessionmaker

Base = declarative_base()


class Team(Base):
    __tablename__ = "teams"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    players = relationship("Player", back_populates="team", cascade="all, delete")


class Player(Base):
    __tablename__ = "players"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    num = Column(Integer, nullable=False)
    team_id = Column(Integer, ForeignKey("teams.id"))
    team = relationship("Team", back_populates="players")


engine = create_engine("sqlite:///sport.db")
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

s = sessionmaker(bind=engine)()

# создание
t1 = Team(name="Спартак")
t2 = Team(name="Зенит")
p1 = Player(name="Иван", num=7, team=t1)
p2 = Player(name="Олег", num=10, team=t1)
p3 = Player(name="Максим", num=9, team=t2)
s.add_all([t1, t2, p1, p2, p3])
s.commit()

# чтение игроков по команде
t = s.query(Team).filter_by(name="Спартак").first()
for p in t.players:
    print(p.name, p.num)

# смена команды у игрока
p3.team = t1
s.commit()
print("после перехода:", [p.name for p in t1.players])

# удаление команды и всех её игроков
s.delete(t1)
s.commit()
print("осталось игроков:", s.query(Player).count())