# database.py
from sqlmodel import SQLModel, create_engine, Session, text
from urllib.parse import quote_plus


password = "mis2025!"
encoded_password = quote_plus(password)


DATABASE_URL = f"postgresql://student:{encoded_password}@176.108.247.125:5432/mis2025"


engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():

    with engine.connect() as conn:
        conn.execute(text('SET search_path TO "Sorokina"'))
        conn.commit()
    

    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
    
        session.execute(text('SET search_path TO "Sorokina"'))
        session.commit()
        yield session