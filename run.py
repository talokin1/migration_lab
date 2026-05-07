import argparse

from main.services.import_service import import_weather_csv


def main():
    parser = argparse.ArgumentParser(
        description="Weather database migration lab"
    )

    subparsers = parser.add_subparsers(dest="command")

    import_parser = subparsers.add_parser("import")
    import_parser.add_argument("--file", required=True)

    args = parser.parse_args()

    if args.command == "import":
        import_weather_csv(args.file)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()