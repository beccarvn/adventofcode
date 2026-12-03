import sys
import os
import importlib
from dotenv import load_dotenv

def validate_inputs():
    year = sys.argv[1]
    if not year.isalnum():
        raise ValueError("year must be alphanumeric")
    day = sys.argv[2]
    if not day.isalnum():
        raise ValueError("day must be alphanumeric")
    filename = "input"
    if len(sys.argv) > 3:
        filename = sys.argv[3]
        if not filename.isalnum():
            raise ValueError("filename must be alphanumeric")
    return year, day, filename


def get_data_dir(year, day):
    data_dir = os.getenv("DATA_PATH")
    return f"{data_dir}/{year}/{day}"


def load_data(dir_name, filename, module):
    if not hasattr(module, "data_type"):
        return load_raw_data(dir_name, filename)
    else:
        data_type = getattr(module, "data_type")
        if data_type == "lines":
            return load_line_data(dir_name, filename)
        elif data_type == "raw":
            return load_raw_data(dir_name, filename)
        else:
            raise ValueError(f"data_type of {data_type} not recognized")

def load_raw_data(dir_name, filename):
    with open(f"{dir_name}/{filename}.txt", "r") as file:
        contents = file.read()
        return contents.rstrip()


def load_line_data(dir_name, filename):
    with open(f"{dir_name}/{filename}.txt", "r") as file:
        contents = file.readlines()
        return contents


if __name__ == "__main__":
    load_dotenv()
    if len(sys.argv) < 3:
        print("usage: python aoc.py <year> <day>\n or python aoc.py <year> <day> <datafile>")
        exit(0)
    year, day, filename = validate_inputs()
    # load the requested module
    module_name = f"{year}.day{day}"
    aoc_module = importlib.import_module(module_name)
    # load the data file
    data_dir_name = get_data_dir(year, day)
    data = load_data(data_dir_name, filename, aoc_module)
    # run the code
    aoc_module.execute(data)
    