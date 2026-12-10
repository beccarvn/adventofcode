""" splits the data into a list of lines """
def to_lines(data: str) -> list[str]:
    return data.strip().split("\n")


""" splits the data into a list of lists, one character per cell """
def to_grid(data: str) -> list:
    grid = []
    for line in to_lines(data):
        grid.append(list(line))
    return grid