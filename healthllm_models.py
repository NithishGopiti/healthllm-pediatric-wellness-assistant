from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, Text, DateTime

Base = declarative_base()

class ConversationHistory(Base):

    __tablename__ = "conversation_history"

    id = Column(Integer, primary_key=True)

    patient_age = Column(Integer)
    user_query = Column(Text)
    generated_response = Column(Text)

    recommendation_type = Column(String(120))

class WellnessRecommendation(Base):

    __tablename__ = "wellness_recommendations"

    id = Column(Integer, primary_key=True)

    category = Column(String(120))
    recommendation = Column(Text)
