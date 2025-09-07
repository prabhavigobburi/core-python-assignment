def compute_averages(students):
    averages = {}
    for name, marks in students.items():
        avg = sum(marks) / len(marks)
        averages[name] = round(avg, 2)
    return averages

def top_performer(students):
    averages = compute_averages(students)
    top = max(averages, key=averages.get)
    return top

students = {"John": [85, 78, 92], "Alice": [88, 79, 95], "Bob": [70, 75, 80]}
print("Average Marks:", compute_averages(students))
print("Top Performer:", top_performer(students))
