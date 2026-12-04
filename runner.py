"""CLI runner for Advent of Code"""

from argparse import ArgumentParser
from loguru import logger
from adventofcode.util.loader import load_data, initiate_module
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    parser = defineParser()
    args = parser.parse_args()
    validate_args(args)
    data = load_data(args.year, args.day, args.testfile)
    instance = initiate_module(args.year, args.day, args.part, data)
    answer = instance.solve()
    print(f"Answer to {args.year}.{args.day:02d} part {args.part} = {answer}")


def validate_args(args) -> None:
    if not 2014 < args.year:
        logger.info("Year must be at least 2015")
        exit()
    elif not 0 < args.day < 26:
        logger.info("Day must be between 1 and 25")
        exit()
    elif args.part not in [1, 2]:
        logger.info("Part must be 1 or 2")
        exit()


def defineParser() -> ArgumentParser:
    parser = ArgumentParser(description="Advent of Code solution runner")
    parser.add_argument(
        "-y",
        "--year",
        dest="year",
        default=-1,
        metavar="YEAR",
        type=int,
        help="Year, starting from 2015",
    )
    parser.add_argument(
        "-d",
        "--day",
        dest="day",
        default=-1,
        metavar="DAY",
        type=int,
        help="Day, 1-25. No leading zero needed",
    )
    parser.add_argument(
        "-p",
        "--part",
        dest="part",
        default=-1,
        metavar="PART",
        type=int,
        help="Which part of the day's problem. Either 1 or 2.",
    )
    parser.add_argument(
        "-t",
        "--testfile",
        dest="testfile",
        default=None,
        metavar="FILENAME",
        type=str,
        help="Optional. Specify the filename of the test data to use instead of input.txt",
    )
    return parser


if __name__ == "__main__":
    main()