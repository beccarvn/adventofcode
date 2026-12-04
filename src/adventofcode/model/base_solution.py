class BaseSolution:
    def __init__(
        self,
        year: int = -1,
        day: int = -1,
        part: int = 1,
        data: str = None
    ) -> None:
        self.year = year
        self.day = day
        self.part = part
        self.data = data


    def solve(self) -> int:
        """ Call either part1() or part2() and return the results"""
        function = getattr(self, f"part{self.part}")
        result = function(self.data)
        return result