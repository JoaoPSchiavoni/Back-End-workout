from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base

# Create a database engine
db = create_engine("sqlite:///database.db")

# Create a base class for all models
Base = declarative_base()
