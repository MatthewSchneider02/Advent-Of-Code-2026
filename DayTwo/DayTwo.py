# Part One:
# In this case, we're using the rainbow spectrum to represent positions. Will follow roygbv pattern     --no indigo? :(
# Robot starts at r
# Input is the instructions of which position to go to next, each counting by one
# i.e. starting at r input reads vror means that the robot will travel 5 units to v, then 1 unit to r, then 1 unit to o, then 5 units to r
# Find the total distance (numer of untis) that the robot will travel by the end of the input

# Simple solution is to mark each letter to a number, add/subtract to get to the next position or number, then add that to the total distance. 
# But I'm going to spend a minute to think of a solution a bit more effecient that may not be as straightforward --Eh whatever I'm fine with this solution for now. We'll see how part two is

total_distance = 0
positions = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5} # Technically creating the dict is step 1, but I did it second, so Step 1.5?

with open('input.txt', 'r') as input:
    # Step one is splitting the input into separate characters to make the positions/distance easy to calculate
    arr_input = list(*input)


# Step two is calculating distances
current_position = positions['r']

for instruction in arr_input:
    total_distance += (positions[instruction] - current_position) % 6 or 6  # This should work because 0 is treated as false, so in an or statement if the remainder here is 0 (meaning it will have to travel 6 units to get to the same color), then 6 will be added to the total distance (in theory)
    current_position = positions[instruction]


print(arr_input)
print(total_distance)


# Part Two:
# Now we have to arrange the input so that the total distance traveled is the maximum possible

# So logically the maximum distance would be to sort the list so that all the letters are group together, starting with r, then alternating the last letter and the next letter in order
# So for example, the sorted input would look something like this:  rrrrrrvvvvvvvvoooooobbbbbbbbbbyyyyyyyggggggg 
    # Note: This was going off the assumption there would be at least one of each. I just noticed the input doesn't have any b, so that is a wrong assumption

# WAIT. I don't have to sort it at all, I don't even have to traverse the list. I just have to count how many there are of each instruction.   
# Then, logically, I should be able to multiply those numbers by six, then do something for the transitions between the letter

# This part is just for counting the numer of each instruction in the input. At first I used .count for each one, but I liked the idea of a for loop better instead of writing each one out. I think behind the screens .count is basically just doing what this for loop is doing anyway
max_distance = 0
instruction_nums = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
current_position = 0

for instruction in arr_input:
    instruction_nums[instruction] += 1

# After writing out a few for loops and seeing my logic fail in realtime (mainly because i made too many assumptions :) ) I realize that it wanted us to implement some form of greedy algorithm. So I'm working on that now
while sum(instruction_nums.values()) > 0:

    best_distance = 0
    best_instruction = None

    for item in instruction_nums:
        if instruction_nums[item] > 0:
            distance = (positions[item] - current_position) % 6 or 6 # Same logic from part one

            if distance > best_distance:
                best_distance = distance
                best_instruction = item

    max_distance += best_distance
    current_position = positions[best_instruction]
    instruction_nums[best_instruction] -= 1

print(max_distance)

