from sqlalchemy import create_engine#conncet python to database
from sqlalchemy.orm import sessionmaker, declarative_base #sessionmaker-to create a session to interact with the database, declarative_base-to create a base model for the database
from dotenv import load_dotenv#load the environment variables from the .env file
import os#os is used to interact with the operating system

#sqlpostgres -> database, sqlalchemy-> python library to interact with the database
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)
sessionmaker = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


