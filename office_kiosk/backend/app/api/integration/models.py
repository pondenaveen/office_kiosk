from datetime import datetime
from sqlalchemy import Column, DateTime, String, Integer, ForeignKey,Date,Text
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import TINYINT
from app.database.base import Base, BaseModel

class IaqModel(Base, BaseModel):
    __tablename__ = "sdb_iaq"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    data = Column(Text, nullable=False)  
    location = Column(String(100), nullable=False)  

    def __repr__(self):
        return f"<IaqModel (id={self.id}, data={self.data})>"

class FootfallModel(Base, BaseModel):
    __tablename__ = "sdb_footfall"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    data = Column(Text, nullable=False)  
    location = Column(String(100), nullable=False) 

    def __repr__(self):
        return f"<FootfallModel (id={self.id}, data={self.data})>"