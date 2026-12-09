from sqlalchemy import Column, Integer, String, Numeric
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class AidsData(Base):
    __tablename__ = "aids_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    indicator = Column(String, nullable=False)
    unit = Column(String, nullable=False)
    subgroup = Column(String, nullable=False)
    time_period = Column(Integer, nullable=False)
    data_value = Column(Numeric, nullable=False)