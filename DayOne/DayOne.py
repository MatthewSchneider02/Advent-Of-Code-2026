# Part One:
# Given an input of nums (seem to all be triple digits), find the three most common that appear
# Return the product of the three nums

# Initial thoughts are to go straightforward with this one; for loop through the input and keep a count of how often we see each number
    # Python dictionary?
answer = 1
three_most_common = []
nums = {}

# Creates the dictionary and counts each time a number appears. Appear as (ID_num, count) for (key, value)
with open('input.txt', 'r') as input:
    for item in input:
        item = int(item)
        if item in nums:
            nums[item] += 1
        else:
            nums[item] = 1
sorted_nums = sorted(nums.items(), key=lambda item: item[1], reverse=True)

# Grabbing the first three items in the list (which should now be the 3 with the largest value after reverse sorting)
three_most_common = sorted_nums[:3]

for item in three_most_common:
    answer *= item[0]
print(answer)


# Part Two:
# Same thing as above, but we need the three least appearing numbers.
# Should just be a repeat of above but with normal sorting and not reverse sorting
    # I'll just copy and paste from above and remove the reverse=True from the sorting and see what happens

answer_2 = 1
three_most_common_2 = []
nums_2 = {}

# Creates the dictionary and counts each time a number appears. Appear as (ID_num, count) for (key, value)
with open('input.txt', 'r') as input:
    for item in input:
        item = int(item)
        if item in nums_2:
            nums_2[item] += 1
        else:
            nums_2[item] = 1
sorted_nums_2 = sorted(nums.items(), key=lambda item: item[1])

# Grabbing the first three items in the list (which should now be the 3 with the largest value after reverse sorting)
three_least_common = sorted_nums_2[:3]

for item in three_least_common:
    answer_2 *= item[0]
print(answer_2)

# I now realize I didn't need to add _2 at the end of most of the variables. Oh well :(