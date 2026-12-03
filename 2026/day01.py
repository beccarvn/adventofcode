import math

data_type = "lines"

def execute(data):
    # assemble the counts
    raw_counts = dict()
    for line in data:
        value = line.rstrip()
        raw_counts[value] = raw_counts.get(value, 0) + 1
    counts = list(sorted(raw_counts.items(), key=lambda item: item[1]))

    # calculate answers
    part_1_answer = math.prod([int(entry[0]) for entry in counts[-3:]])
    part_2_answer = math.prod([int(entry[0]) for entry in counts[:3]])
    print(f"Part 1 answer: {part_1_answer}")
    print(f"Part 2 answer: {part_2_answer}")
