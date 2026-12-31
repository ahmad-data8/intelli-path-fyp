from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, JSON, DateTime
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class User(Base):
  _tablename_ = "users"
  id = Column(Integer, primary_key=True, index=True)
  full_name = Column(String, nullable=False)
  email = Column(String, unique=True, index=True, nullable=False)
  hashed_password = Column(String, nullable=False)
  role = Column(String, default="student")  # student, advisor, admin
  is_active = Column(Boolean, default=True)
  created_at = Column(DateTime, default=datetime.utcnow)


class StudentProfile(Base):
  _tablename_ = "student_profiles"
  id = Column(Integer, primary_key=True, index=True)
  user_id = Column(Integer, ForeignKey("users.id"), unique=True)
  current_education = Column(String)
  interests = Column(JSON, default=[])
  riasec_scores = Column(JSON, default={})
  user = relationship("User")


class AptitudeAttempt(Base):
  _tablename_ = "aptitude_attempts"
  id = Column(Integer, primary_key=True, index=True)
  user_id = Column(Integer, ForeignKey("users.id"))
  theta_ability = Column(Float, default=0.0)
  scores_by_domain = Column(JSON, default={})
  completed_at = Column(DateTime, default=datetime.utcnow)
