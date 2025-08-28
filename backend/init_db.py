#!/usr/bin/env python3
"""
Database initialization script for Civic Voting Platform
"""

from sqlalchemy import create_engine
from database import Base, SQLALCHEMY_DATABASE_URL
from models import Issue, Comment
import os

def create_database():
    """Create all database tables"""
    try:
        # Ensure database directory exists
        db_dir = os.path.dirname(SQLALCHEMY_DATABASE_URL.replace("sqlite:///", ""))
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
        
        engine = create_engine(SQLALCHEMY_DATABASE_URL)
        Base.metadata.create_all(bind=engine)
        print("✅ Database tables created successfully!")
        
        # Add some sample data
        add_sample_data(engine)
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        raise

def add_sample_data(engine):
    """Add sample data for testing"""
    from sqlalchemy.orm import sessionmaker
    
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(Issue).first():
            print("📝 Sample data already exists, skipping...")
            return
        
        # Sample issues
        sample_issues = [
            Issue(
                title="Improve Public Transportation",
                description="We need better bus routes and more frequent services in our area.",
                likes=15
            ),
            Issue(
                title="Fix Potholes on Main Street",
                description="The road conditions are terrible and need immediate attention.",
                likes=8
            ),
            Issue(
                title="Add More Street Lights",
                description="Several areas lack proper lighting, making them unsafe at night.",
                likes=12
            )
        ]
        
        for issue in sample_issues:
            db.add(issue)
        
        db.commit()
        print("✅ Sample data added successfully!")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error adding sample data: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_database()