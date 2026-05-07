import enum

from sqlalchemy import (
    Column,
    Integer,
    Float,
    Boolean,
    ForeignKey,
    Enum
)

from sqlalchemy.orm import relationship

from main.database import Base


class PrecipitationLevel(enum.Enum):
    NO_PRECIPITATION = "NO_PRECIPITATION"
    LIGHT = "LIGHT"
    MODERATE = "MODERATE"
    HEAVY = "HEAVY"


class PrecipitationInfo(Base):
    __tablename__ = "precipitation_info"

    id = Column(Integer, primary_key=True, autoincrement=True)

    weather_record_id = Column(
        Integer,
        ForeignKey("weather_records.id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    precip_mm = Column(Float, nullable=True)
    precip_in = Column(Float, nullable=True)

    precipitation_level = Column(
        Enum(PrecipitationLevel, native_enum=False),
        nullable=False
    )

    is_good_to_go_out = Column(Boolean, nullable=False)

    weather_record = relationship(
        "WeatherRecord",
        back_populates="precipitation_info"
    )