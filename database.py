from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL="postgresql+psycopg2://sir_student_user:0k6Ua1prErjBrIawqryW0PPMkMHOCGIC@dpg-dcqc81p42hec73b8i620-a.oregon-postgres.render.com/sir_student"

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()

