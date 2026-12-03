data_type = "raw"


def part_one(data):
    waypoints = "roygbv"
    count = 0
    current = waypoints.find("r") # start on red

    for step in data.strip():
        next = waypoints.find(step)
        distance = 0
        if next > current:
            distance = next - current
        else:
            distance= (len(waypoints) - current) + next
        count += distance
        # print(f"{current} -> {next} = {distance}... total={count}")
        current = next
    return count


def part_two(data):
    distance = 0
    instructions_used = 0
    # given that we start on a "r", "rvbgyo" is the order that will give the longest distance
    for letter in "rvbgyo":
        # a full loop to get back to this same letter is 6 units
        count = data.count(letter)
        print (f"number of {letter}: {count}")
        distance += count * 6
        print (f"distance: {distance}")
        # if we still have instructions left to use, the jump to the next waypoint is going to be 5 units,
        # not 6. Preemptively subtract one now rather than trying to take care of it in the next loop.
        instructions_used += count
        print(f"used: {instructions_used}")
        print(f"data length: {len(data)}\n")
        if instructions_used < len(data):
            distance -= 1
    return distance


def execute(data):
    part_one_answer = part_one(data)
    print("Part 1 answer: " + str(part_one_answer))
    part_two_answer = part_two(data)
    print("part 2 answer: " + str(part_two_answer))
