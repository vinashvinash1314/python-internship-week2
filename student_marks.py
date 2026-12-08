names = ["Arun", "Bala", "Charan", "Divya", "Elango",
         "Farhan", "Gita", "Hari", "Indu", "Jeeva"]
marks = [78, 92, 65, 88, 45, 72, 95, 58, 81, 69]

topper_index = marks.index(max(marks))
lowest_index = marks.index(min(marks))
average = sum(marks) / len(marks)

count_above = 0
for m in marks:
    if m > average:
        count_above += 1

print("Topper:", names[topper_index], "with", marks[topper_index], "marks")
print("Lowest scorer:", names[lowest_index], "with", marks[lowest_index], "marks")
print("Class average:", average)
print("Students above average:", count_above)
