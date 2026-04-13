from sqlalchemy import Column, Integer, String, ForeignKey

class Schedule(Base):
    __tablename__ = "schedules"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    workout_id = Column("workout_id", Integer, ForeignKey("workouts.id"), nullable=False)
    date = Column("date", String(100), nullable=False)
    status = Column("status", String(100), nullable=False)

    def __init__(self, workout_id, date, status):
        self.workout_id = workout_id
        self.date = date
        self.status = status