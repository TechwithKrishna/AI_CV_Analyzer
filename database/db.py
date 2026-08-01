from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    Text
)

from sqlalchemy.orm import declarative_base, sessionmaker


# Database Connection
engine = create_engine(
    "sqlite:///cv_analyzer.db",
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


# Table
class Result(Base):

    __tablename__ = "results"

    id = Column(Integer, primary_key=True, index=True)

    resume_name = Column(String)

    ats_score = Column(Float)

    matched_skills = Column(Text)

    missing_skills = Column(Text)

    ai_feedback = Column(Text)


# Create Table
Base.metadata.create_all(engine)


# Save Result
def save_result(
    resume_name,
    ats_score,
    matched_skills,
    missing_skills,
    ai_feedback
):

    session = SessionLocal()

    result = Result(

        resume_name=resume_name,

        ats_score=ats_score,

        matched_skills=", ".join(matched_skills),

        missing_skills=", ".join(missing_skills),

        ai_feedback=ai_feedback

    )

    session.add(result)

    session.commit()

    session.close()