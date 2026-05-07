from main.repositories.weather_repository import find_weather_by_country_and_date


def print_weather_report(country: str, date_value):
    records = find_weather_by_country_and_date(country, date_value)

    if not records:
        print("No records found")
        return

    for record in records:
        precipitation = record.precipitation_info

        print(f"Country: {record.country}")
        print(f"Location: {record.location_name}")
        print(f"Region: {record.region}")
        print(f"Last updated: {record.last_updated}")
        print(f"Temperature: {record.temperature_celsius} °C")
        print(f"Condition: {record.condition_text}")
        print(f"Humidity: {record.humidity}")
        print(f"Cloud: {record.cloud}")
        print(f"Sunrise: {record.sunrise}")
        print(f"Sunset: {record.sunset}")

        if precipitation:
            print(f"Precipitation mm: {precipitation.precip_mm}")
            print(f"Precipitation inches: {precipitation.precip_in}")
            print(f"Precipitation level: {precipitation.precipitation_level.value}")
            print(
                "Good to go out:",
                "Yes" if precipitation.is_good_to_go_out else "No"
            )