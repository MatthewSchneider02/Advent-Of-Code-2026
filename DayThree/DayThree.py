# Let's be careful with assumptions today, they made yesterdays' problem harder 

# Part One
# Given a grid of trees (#) and ground (.) as input
# Need to find the total number of squares made by the # (they can overlap) 

# Go line by line, mark position of first #, go until find next # on line, mark length of that side, see if there is another # at those 2 columns at the row that is that side length down?
    # Two for loops, nested
    # Would need to keep searching the line for other # found after the second one, then repeat use the second # as the marker for the first, searching for a new second one, until there is no more "second" # found in the line
    # This is the first solution that came to mind. Probably the most straightforward but not the most efficient (brute force)
    # Turn the grid into a dict/hashmap for this to be easier
        # A list is better here because we just have a set of coords, not a matching value for the key-value pair

total_num_squares = 0
tree_coords = list()
x_coord = 0
y_coord = 0

# This runs through each line in the input, going column by column checking for # values, incrementing the coordinate on the grid that it is on. When a # is found, add that to the tree_coords set
with open('input.txt', 'r') as input:
    for line in input:
        line = line.strip()
        for item in line:
            if item == "#":
                tree_coords.append((x_coord,y_coord))
            x_coord += 1
        x_coord = 0
        y_coord += 1

# print (tree_coords)   #For testing

# Now for checking for squares.
# I'm getting a vague recollection of a very similar problem used for last years Advent of Code I think. Maybe I'll look after this, but I don't want to just copy that work if that's true

# Loops through the list to compare trees found in the same row
for i in range(len(tree_coords)):
    for j in range(i + 1, len(tree_coords)):
        tree_1 = tree_coords[i]
        tree_2 = tree_coords[j]

        # When the trees are in the same row, we'll find the distance between the two to use as the side length
        if tree_1[1] == tree_2[1]:
            side_distance = abs(tree_1[0] - tree_2[0])

            bottom_tree_1 = (tree_1[0], tree_1[1] + side_distance)
            bottom_tree_2 = (tree_2[0], tree_2[1] + side_distance)

            # If there exists trees at the coords that side length away in rows (thus making a square), we add a square to the total count
            if bottom_tree_1 in tree_coords and bottom_tree_2 in tree_coords:
                total_num_squares += 1
print(total_num_squares)        


# Part Two:
# Same as above, need the total number of squares found in the grid
# But the criteria of squares is different, they can be rotated/angled (thus meaning that the corners may not be on the same row as each other).

# Okay so first thought, we can just reuse all the code from above, except perhaps the part about calculating the total number of squares
    # Though we may still be able to use that, just have to add criteria for rotating the square. Not sure yet

    # This feels more like a math problem. I have to think about the properties of a square, and how rotating effect the corner cordinates (and side length?). I was okay at math, but not excited to work through this :)
                                            #Ignore ----->          # So let's start from the top. If we have a set of cordinates forming a square, lets say (x, y), (2x, y), (x, 2y), and (2x, 2y) and we rotate it, what happens to the coords
                                                                    # Rotating any particular point moves it by the same number of units, which could be spread across their two coordinates with addition or subraction. 
                                                                    # So (x + 2, y), (2x, y + 2), (x + 1, 2y + 1), (2x + 1, 2y + 1)? 
        # Let's try a different thought process.......What about side length? That will have to stay the same with the coordinates moving to keep it a square. I even used that in part one
            # I'm going to use real number coordinates this time because the abstract variables were givng me a headache
            # (2, 2), (4, 4). (2, 4), (4, 2). Side length of 2 (to the basics, how do you get that)
                # Side length is = coord_1 - either_side_coordinate (just x, or y). So 2 = abs((x, 2) - (x, 4))
                # Because we're going to rotate the square, we need the edge vector, not just side length
                    # edge vector = (2, 2) - (2, 4) = (0, -2)
                    # So if we were to rotate the edge 90 degrees (we only have to worry about 90 degrees because it's a square), we get:
                        # Clockwise: (-2, 0)    Counterclockwise: (2, 0)
                        # How does this help/how can I code a loop to find these coordinates as well?
                            # If we add the rotation vectory that we found above (clockwise and counterclockwise, just as different parts), we should be able to find the coordinates of the other trees/corners
                            # Rotating the vector 90 degrees means swapping the coordinates and changing one sign
                            # I think I could use the previous code from part one, but add criteria that inclues coordinates when rotating the edge vector



total_num_squares = 0
# Need this variable for part 2 to make sure that we don't double count any squares
found_squares =[]

# Loops through the list to compare trees found in the same row. Same as part one
for i in range(len(tree_coords)):
    for j in range(i + 1, len(tree_coords)):
        tree_1 = tree_coords[i]
        tree_2 = tree_coords[j]

        # Instead of the side distance calculations/if statement from part one, we'll calculate the edge vector here
        # I haven't gotten to use dx or dy since calculus. Fun
        dx = tree_2[0] - tree_1[0]
        dy = tree_2[1] - tree_1[1]

        # For rotating the square clockwise
        rotated_dx = -dy
        rotated_dy= dx

        tree_3 = (tree_1[0] + rotated_dx, tree_1[1] + rotated_dy)
        tree_4 = (tree_2[0] + rotated_dx, tree_2[1] + rotated_dy)

        # Checks whether those coords have trees
        if tree_3 in tree_coords and tree_4 in tree_coords:
            square = sorted([tree_1, tree_2, tree_3, tree_4])

            # This is to make sure we don't double count any squares
            if square not in found_squares:
                found_squares.append(square)
                total_num_squares += 1


        # Checking for rotating the square counterclockwise. Same code as clockwise, but different rotated calculations.
        # Probably a more efficient way to do this. This is just a repeat of the code above. For loop or separate function maybe. Too late now, I don't really care tbh as long as this works
        rotated_dx = dy
        rotated_dy = -dx

        tree_3 = (tree_1[0] + rotated_dx, tree_1[1] + rotated_dy)
        tree_4 = (tree_2[0] + rotated_dx, tree_2[1] + rotated_dy)

        if tree_3 in tree_coords and tree_4 in tree_coords:
            square = tuple(sorted((tree_1, tree_2, tree_3, tree_4)))

            if square not in found_squares:
                found_squares.append(square)
                total_num_squares += 1

print(total_num_squares)

# This solution takes awhile to run, like a full minute or two. Surely there's a better method? IDK