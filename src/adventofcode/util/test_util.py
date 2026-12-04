from adventofcode.util.loader import initiate_module, load_data

def run_test(year: int, day: int, part: int, filename: str = None, data: str = None):
    if data is None:
        if filename is not None:
            data = load_data(year, day, filename)
        else:
            data = load_data(year, day)
    instance = initiate_module(year, day, part, data)
    answer = instance.solve()
    return answer
