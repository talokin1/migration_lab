from datetime import datetime

import pandas as pd

from main.database import SessionLocal
from main.models.weather import WeatherRecord


def parse_time(value):
    if pd.isna(value):
        return None

    value = str(value).strip()

    for fmt in ("%I:%M %p", "%H:%M:%S", "%H:%M"):
        try:
            return datetime.strptime(value, fmt).time()
        except ValueError:
            continue

    return None


def get_value(row, column_name, default=None):
    if column_name not in row:
        return default

    value = row[column_name]

    if pd.isna(value):
        return default

    return value


def import_weather_csv(csv_path: str):
    df = pd.read_csv(csv_path)

    session = SessionLocal()

    try:
        for _, row in df.iterrows():
            record = WeatherRecord(
                country=get_value(row, "country"),
                location_name=get_value(row, "location_name"),
                region=get_value(row, "region"),

                last_updated=pd.to_datetime(
                    get_value(row, "last_updated")
                ).to_pydatetime(),

                temperature_celsius=get_value(row, "temperature_celsius"),
                condition_text=get_value(row, "condition_text"),

                humidity=get_value(row, "humidity"),
                cloud=get_value(row, "cloud"),

                # precip_mm=get_value(row, "precip_mm"),
                # precip_in=get_value(row, "precip_in"),

                sunrise=parse_time(get_value(row, "sunrise")),
                sunset=parse_time(get_value(row, "sunset")),
            )

            session.add(record)

        session.commit()
        print(f"Imported {len(df)} rows")

    except Exception as error:
        session.rollback()
        raise error

    finally:
        session.close()