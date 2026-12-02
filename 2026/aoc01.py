""" 2026 aoc01 """

with open("input01.txt", "r", encoding="utf-8") as f:
    input_list = f.read().splitlines()

counter = {}
for x in input_list:
    if x in counter:
        counter[x] += 1
    else:
        counter[x] = 1

sorted_counter = sorted(counter.items(), key=lambda item: item[1], reverse=True)

answer1 = int(sorted_counter[0][0])*int(sorted_counter[1][0])*int(sorted_counter[2][0])
answer2 = int(sorted_counter[-1][0])*int(sorted_counter[-2][0])*int(sorted_counter[-3][0])

print("Answer 1:", answer1)
print("Answer 2:", answer2)
