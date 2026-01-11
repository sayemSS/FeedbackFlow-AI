from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey
from database import Base
import datetime

class Feedback(Base):
    __tablename__ = "feedbacks"
    
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String(100))
    feedback_text = Column(Text, nullable=False)
    created_at = Column(TIMESTAMP, default=datetime.datetime.now)

class Analysis(Base):
    __tablename__ = "analysis"
    
    id = Column(Integer, primary_key=True, index=True)
    feedback_id = Column(Integer, ForeignKey("feedbacks.id"))
    sentiment = Column(String(20))
    keywords = Column(Text)
    analyzed_at = Column(TIMESTAMP, default=datetime.datetime.now)