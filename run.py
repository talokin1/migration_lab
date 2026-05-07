import argparse
from datetime import datetime

from main.services.import_service import import_weather_csv
from main.services.weather_service import print_weather_report


def main():
    parser = argparse.ArgumentParser(
        description="Weather database migration lab"
    )

    subparsers = parser.add_subparsers(dest="command")

    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("--file", required=True)

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("--country", required=True)
    search_parser.add_argument("--date", required=True)

    args = parser.parse_args()

    if args.command == "import":
        import_weather_csv(args.file)

    elif args.command == "search":
        date_value = datetime.strptime(args.date, "%Y-%m-%d").date()
        print_weather_report(args.country, date_value)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()