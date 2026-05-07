from sqlalchemy import func

from main.database import SessionLocal
from main.models.weather import WeatherRecord
from main.models.precipitation import PrecipitationInfo


def find_weather_by_country_and_date(country: str, date_value):
    session = SessionLocal()

    try:
        records = (
            session.query(WeatherRecord)
            .join(PrecipitationInfo)
            .filter(WeatherRecord.country == country)
            .filter(func.date(WeatherRecord.last_updated) == date_value)
            .all()
        )

        for record in records:
            _ = record.precipitation_info

        return records

    finally:
        session.close()