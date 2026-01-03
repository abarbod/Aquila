"""SQLAlchemy database models"""
from sqlalchemy import Column, String, DateTime, JSON, Integer
from sqlalchemy.sql import func
from app.database import Base


class RateBook(Base):
    """Rate book model"""
    __tablename__ = "rate_books"
    
    id = Column(Integer, primary_key=True, index=True)
    version = Column(String, unique=True, index=True, nullable=False)
    parameters = Column(JSON, nullable=False)
    effective_date = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class QuoteAuditLog(Base):
    """Quote audit log model"""
    __tablename__ = "quote_audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    quote_id = Column(String, index=True, nullable=False)
    input_hash = Column(String, index=True, nullable=False)
    quote_hash = Column(String, index=True, nullable=False)
    request_json = Column(JSON, nullable=False)
    response_json = Column(JSON, nullable=False)
    rate_book_version = Column(String, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


