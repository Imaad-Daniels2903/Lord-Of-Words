
class Base:
    def __int__(self, name:str,  description:str):
        self.name = name
        self.description = description


class Room(Base):
    def __init__(self,name:str,  description:str, items:list[Item], actions:list[Action], rooms:list[Room], prev_room:Room):
        super(name, description)
        self.items = items
        self.actions = actions
        self.rooms = rooms


class Item(Base):
    def __init__(self, name:str, description:str, space:int):
        super(name, description)
        self.space = space


class Action(Base):
    def __init__(self, name:str, description:str):
        super(name, description)
        self.done = False