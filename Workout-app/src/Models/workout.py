from sqlalchemy import Column, Integer, String, ForeignKey

class Workout(Base):
    __tablename__ = "workouts"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    name = Column("name", String(100), nullable=False)
    description = Column("description", String(100), nullable=False)
    user_id = Column("user_id", Integer, ForeignKey("users.id"), nullable=False)

    def __init__(self, name, description, user_id):
        self.name = name
        self.description = description
        self.user_id = user_id

class WorkoutExercise(Base):
    __tablename__ = "workout_exercises"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    workout_id = Column("workout_id", Integer, ForeignKey("workouts.id"), nullable=False)
    exercise_id = Column("exercise_id", Integer, ForeignKey("exercises.id"), nullable=False)
    sets = Column("sets", Integer, nullable=False)
    reps = Column("reps", Integer, nullable=False)
    weight = Column("weight", Integer, nullable=False)

    def __init__(self, workout_id, exercise_id, sets, reps, weight):
        self.workout_id = workout_id
        self.exercise_id = exercise_id
        self.sets = sets
        self.reps = reps
        self.weight = weight