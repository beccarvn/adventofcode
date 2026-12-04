"""CLI runner for Advent of Code
"""

from argparse import ArgumentParser
from loguru import logger


def main() -> None:
    parser = defineParser()
    args = parser.parse_args()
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
    return parser



if __name__ == "__main__":
    main()
