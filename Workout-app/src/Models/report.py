from sqlalchemy import Column, Integer, String, ForeignKey

class Report(Base):
    __tablename__ = "reports"
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    user_id = Column("user_id", Integer, ForeignKey("users.id"), nullable=False)
    date = Column("date", String(100), nullable=False)
    volume = Column("volume", Integer, nullable=False)
    progress = Column("progress", String(100), nullable=False)

    def __init__(self, user_id, date, volume, progress):
        self.user_id = user_id
        self.date = date
        self.volume = volume
        self.progress = progress