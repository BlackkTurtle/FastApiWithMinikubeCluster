import os
import time
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

# Спочатку підключимся до postgres БД для створення fastapi_db
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres@localhost:5432/fastapi_db")

engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def init_db():
    """Ініціалізувати PostgreSQL БД"""
    max_retries = 30
    connected = False
    
    for attempt in range(max_retries):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
                conn.commit()
            print("✓ Connected to PostgreSQL!")
            connected = True
            break
        except Exception as e:
            print(f"Attempt {attempt + 1}/{max_retries}: Waiting for PostgreSQL...")
            time.sleep(1)
    
    if not connected:
        print("✗ Failed to connect to PostgreSQL!")
        return
    
    # Створити таблиці через SQLAlchemy
    try:
        print("Creating tables...")
        Base.metadata.create_all(bind=engine)
        print("✓ PostgreSQL tables created!")
    except Exception as e:
        print(f"Error creating tables: {e}")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
    print("✓ Database initialized successfully!")