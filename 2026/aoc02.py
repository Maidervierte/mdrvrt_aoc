""" 2026 aoc02 """

with open("input02.txt", "r", encoding="utf-8") as f:
    input_list = f.read().strip()

input_list = input_list.replace("r", "6")
input_list = input_list.replace("o", "1")
input_list = input_list.replace("y", "2")
input_list = input_list.replace("g", "3")
input_list = input_list.replace("b", "4")
input_list = input_list.replace("v", "5")

input_list = [int(x) for x in input_list]

waypoints = ['r', 'o', 'y', 'g', 'b', 'v']

cur_wp = 0
answer1 = 0
for x in input_list:
    if x == cur_wp:
        answer1 += 6
    elif x > cur_wp:
        answer1 += x - cur_wp
    else:
        answer1 += 6 - cur_wp + x
    cur_wp = x

input_list.sort(reverse=True)

cur_wp = 0
answer2 = 0
for x in input_list:
    if x == cur_wp:
        answer2 += 6
    elif x > cur_wp:
        answer2 += x - cur_wp
    else:
        answer2 += 6 - cur_wp + x
    cur_wp = x

print("Answer 1:", answer1)
print("Answer 2:", answer2)
