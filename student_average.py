name = input("Student name: ")

grades = input("Enter grades separated by space: ")
grades_list = list(map(int, grades.split()))

average = sum(grades_list) / len(grades_list)

status = "Passed" if average >= 60 else "Failed"

with open("results.txt", "a") as file:
    file.write(f"{name} - Average: {average:.2f} - {status}\n")

print(f"{name}'s average: {average:.2f}")
print("Status:", status)
