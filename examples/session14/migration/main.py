from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker
from models import Base, User

# Kapcsolati string
DATABASE_URL = "postgresql+psycopg2://user:password@localhost:5432/database2"

# SQLAlchemy motor és session
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()

if __name__ == "__main__":
    uj_user = User(nev="Kovács Béla", email="bela@example.com")
    session.add(uj_user)
    session.commit()