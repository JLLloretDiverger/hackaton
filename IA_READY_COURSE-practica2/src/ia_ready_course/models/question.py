from datetime import datetime
from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, Float, DateTime
from ..database.sqlalchemy import Base


class Question(Base):
    __tablename__ = "questions"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, default=datetime.now())
    api_key = Column(String, nullable=False)
    question = Column(String, nullable=False)
    response = Column(String, default="")
    tokens_used = Column(Integer, default=0)
    execution_time_ms = Column(Float, default=0.0)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, description="La pregunta del usuario")