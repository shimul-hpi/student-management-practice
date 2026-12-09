from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime
from database import Base

class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, autoincrement= True)
    name = Column(String(50))
    roll = Column(String(50), unique=True, nullable=False)
    session = Column(String(50))
    email = Column(String(50))
    phone = Column(String(12))
    address = Column(String(50))
    department = Column(String(50))
    created_at = Column(DateTime, default=datetime.now())
    updated_at = Column(DateTime , onupdate=datetime.now())

 