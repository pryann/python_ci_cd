from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

# Alap osztály definíció
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    nev = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    desc = Column(String)

    def __repr__(self):
        return f"<User(nev='{self.nev}', email='{self.email}')>"
