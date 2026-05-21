from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class User(Base):

    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    units = Column(Integer)
    total_bill = Column(Float)
    bill_image_path = Column(String)