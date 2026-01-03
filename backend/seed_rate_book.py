"""Seed initial rate book"""
import sys
from datetime import datetime
from sqlalchemy.exc import OperationalError
from sqlalchemy import text
from app.database import SessionLocal, engine
from app.models.database import RateBook, Base
from app.config.rate_book_loader import get_default_rate_book_parameters


def seed_rate_book():
    """Seed the default rate book"""
    try:
        # Test connection first
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except OperationalError as e:
        print("=" * 60)
        print("ERROR: Cannot connect to PostgreSQL database")
        print("=" * 60)
        print(f"\nError details: {e}")
        print("\nPlease ensure:")
        print("1. PostgreSQL is running")
        print("2. Database 'aquila' exists (or update DATABASE_URL)")
        print("3. Credentials in DATABASE_URL are correct")
        print("\nTo set DATABASE_URL, create a .env file in backend/ with:")
        print("  DATABASE_URL=postgresql://username:password@localhost:5432/aquila")
        print("\nOr use Docker Compose:")
        print("  docker-compose up -d postgres")
        print("=" * 60)
        sys.exit(1)
    
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        print(f"Error creating tables: {e}")
        sys.exit(1)
    
    db = SessionLocal()
    try:
        # Check if rate book already exists
        existing = db.query(RateBook).filter(RateBook.version == "RB-2026.01.0").first()
        if existing:
            print("Rate book RB-2026.01.0 already exists (skipping)")
            return
        
        # Create new rate book
        rate_book = RateBook(
            version="RB-2026.01.0",
            parameters=get_default_rate_book_parameters(),
            effective_date=datetime(2026, 1, 1)
        )
        
        db.add(rate_book)
        db.commit()
        print("✓ Rate book RB-2026.01.0 seeded successfully")
    except Exception as e:
        db.rollback()
        print(f"Error seeding rate book: {e}")
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    seed_rate_book()

