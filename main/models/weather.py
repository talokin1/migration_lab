from sqlalchemy import Column, Integer, String, Float, DateTime, Time

from main.database import Base


class WeatherRecord(Base):
    __tablename__ = "weather_records"

    id = Column(Integer, primary_key=True, autoincrement=True)

    country = Column(String(100), nullable=False)
    location_name = Column(String(150), nullable=True)
    region = Column(String(150), nullable=True)

    last_updated = Column(DateTime, nullable=False)

    temperature_celsius = Column(Float, nullable=True)
    condition_text = Column(String(255), nullable=True)

    humidity = Column(Integer, nullable=True)
    cloud = Column(Integer, nullable=True)

    precip_mm = Column(Float, nullable=True)
    precip_in = Column(Float, nullable=True)

    sunrise = Column(Time, nullable=True)
    sunset = Column(Time, nullable=True)