from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL="postgresql+psycopg2://my_student_user:osNgzdCUEGEvezNrL1RI5pPlCjUgWqLj@dpg-dcqc0jl9el5s738iio8g-a.oregon-postgres.render.com/my_student"

engine=create_engine(DATABASE_URL)

SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()

