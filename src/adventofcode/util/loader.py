import importlib
import os
from typing import cast

from adventofcode.model.base_solution import BaseSolution


def initiate_module(year, day, part, data):
    module = load_module(year, day)
    module_cls = module.Solution
    if not issubclass(module_cls, BaseSolution):
        raise TypeError(f"class for {year}.{day} must extend BaseSolution")
    module_cls_typed: type[BaseSolution] = cast(type[BaseSolution], module_cls)
    return module_cls_typed(year=year, day=day, part=part, data=data)


def load_module(year, day):
    module_name = f"adventofcode._{year}.day{day:02d}"
    module = importlib.import_module(module_name)
    return module


def load_data(year, day, filename = None) -> None:
    filepath = ""
    if filename is None:
        # use input.txt from the aoc website, which should be stored in the
        # $DATA_PATH/year folder as dayXX_input.txt
        data_dir = os.getenv("DATA_PATH")
        filepath = f"{data_dir}/{year}/day{day:02d}_input.txt"
    else:
        # file should be in test data
        data_dir = os.getenv("TEST_DATA_PATH")
        filepath = f"{data_dir}/{year}/data/day{day:02d}_{filename}.txt"
    with open(filepath, "r") as file:
        data = file.read()
    return data
