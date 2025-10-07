from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Provide a DB session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def insert_energy_data(df, table_name="energy_data"):
    """Insert processed energy data into PostgreSQL."""
    try:
        df.to_sql(table_name, con=engine, if_exists="append", index=False)
        print(f"✅ Inserted {len(df)} records into {table_name}.")
    except Exception as e:
        print(f"❌ Database insertion failed: {e}")
