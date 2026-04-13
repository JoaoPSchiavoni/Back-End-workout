from sqlalchemy import Column, Integer, String, ForeignKey

class Exercise(Base):
    __tablename__ = "exercises"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String(100), nullable=False)
    description = Column("description", String(100), nullable=False)
    muscle_group = Column("muscle_group", String(100), nullable=False)

    def __init__(self, name, description, muscle_group):
        self.name = name
        self.description = description
        self.muscle_group = muscle_group