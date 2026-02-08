from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:Rajdeep456!@localhost:5000/telusko"
engine = create_engine(db_url)

session = sessionmaker(autocommit = False, autoflush = False, bind = engine)

