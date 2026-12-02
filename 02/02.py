def sort_program(program, waypoints):
    sorted_program = ""
    index = 0
    count_index = 0
    while count_index < len(waypoints):
        for i in range(0, len(program)):
            if program[i] == waypoints[index]:
                sorted_program += program[i]
        index = (index - 1) % len(waypoints) 
        count_index += 1
    return sorted_program

def calc_steps(program, waypoints):
    iw = res = 0
    for i in range(0, len(program)):
        iw += 1
        res += 1
        while program[i] != waypoints[iw%len(waypoints)]:
            iw += 1
            res += 1
        #print(f"Found {program[i]} at {iw}")
    return res

with open("input.txt") as f:
    program = f.read().strip()

waypoints = "roygbv"

print(f"Part 1: {calc_steps(program, waypoints)}")

sorted_program = sort_program(program, waypoints)

print(f"Part 2: {calc_steps(sorted_program, waypoints)}")