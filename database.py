from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL="postgresql+psycopg2://student_database_w6kn_user:qQrVbrl4aQASRSA3JILrQLQfx5MRb7wQ@dpg-dcq9mhjl550s73b2nvk0-a.oregon-postgres.render.com/student_database_w6kn"

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()

