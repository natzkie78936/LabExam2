class student:

    def __init__(self):
        self.grades = []

    def get_total(self, grade):
        if grade >= 0 and grade <= 100:
            self.grades.append(grade)
        else:
            print("Ignore Negatives and above 100")

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

    def point(self, average):
        return round(((100 - average) + 10) / 10, 2)

    def brackets(self, average):
        if average < 50:
            return "Dropped"
        elif average < 75:
            return "Failed"
        elif average >= 75 and average <= 79:
            return "Passed - Satisfactory"
        elif average >= 80 and average <= 84:
            return "Passed - Good"
        elif average >= 85 and average <= 89:
            return "Passed - Average"
        elif average >= 90 and average <= 99:
            return "Passed - Very Good"
        elif average == 100:
            return "Passed - Excellent"
        else:
            return "Invalid Average"

    def show_results(self):
        if len(self.grades) == 0:
            print("No valid grades entered")
            return

        print("Grades entered:", self.grades)
        average = self.average()
        point = self.point(average)
        brackets = self.brackets(average)

        print(f"Average Grade: {average:.2f}")
        print(f"Point Grade: {point}")
        print(f"Remarks: {brackets}")


grading = student()

for i in range(4):
    try:
        score = int(input(f"Enter grade: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
grading.get_total(score)
grading.show_results()
