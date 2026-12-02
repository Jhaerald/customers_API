import os
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))

DATABASE_URL = f"mysql+pymysql://root:{DB_PASSWORD}@localhost:3306/customer_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()