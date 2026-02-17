import os
import sys

class Grade:
    """
    This class stores grade thresholds, scores, weights,
    and history of all scores for each category.
    """
    # Grade thresholds
    a = 90
    b = 80
    c = 70
    d = 60

    # Scores
    test = 0
    homework = 0
    project = 0
    final = 0
    quizzes = 0
    midterm = 0
    attendance = 0

    # Weights
    test_weight = 0
    homework_weight = 0
    project_weight = 0
    final_weight = 0
    quizzes_weight = 0
    midterm_weight = 0
    attendance_weight = 0

    # Store all scores history
    test_scores = []
    homework_scores = []
    project_scores = []
    final_scores = []
    quizzes_scores = []
    midterm_scores = []
    attendance_scores = []

def scanning():
    """
    Reads the grade.txt file and separates it into two categories:
    1. [weights] section — assigns the weights directly.
    2. [scores] section — averages multiple scores for each category
       and stores them in history arrays.
    """
    # Determine folder of executable or script
    if getattr(sys, 'frozen', False):
        # Running as exe
        script_dir = os.path.dirname(sys.executable)
    else:
        # Running as Python script
        script_dir = os.path.dirname(os.path.abspath(__file__))

    grade_file = os.path.join(script_dir, 'grade.txt')

    mode = None  # Will be 'weights' or 'scores'

    with open(grade_file, 'r') as file:
        for line in file:
            parts = line.split()
            if not parts:
                continue

            # Detect section headers
            if parts[0] == '[weights]':
                mode = 'weights'
                continue
            elif parts[0] == '[scores]':
                mode = 'scores'
                continue

            category = parts[0]
            values = list(map(int, parts[1:]))

            if mode == 'weights':
                # Assign weights directly (no averaging)
                if category == 'test':
                    Grade.test_weight = values[0]
                elif category == 'homework':
                    Grade.homework_weight = values[0]
                elif category == 'project':
                    Grade.project_weight = values[0]
                elif category == 'final':
                    Grade.final_weight = values[0]
                elif category == 'quizzes':
                    Grade.quizzes_weight = values[0]
                elif category == 'midterm':
                    Grade.midterm_weight = values[0]
                elif category == 'attendance':
                    Grade.attendance_weight = values[0]

            elif mode == 'scores':
                # Average multiple scores
                average = sum(values) / len(values)

                if category == 'test':
                    Grade.test = average
                    Grade.test_scores.append(average)
                elif category == 'homework':
                    Grade.homework = average
                    Grade.homework_scores.append(average)
                elif category == 'project':
                    Grade.project = average
                    Grade.project_scores.append(average)
                elif category == 'final':
                    Grade.final = average
                    Grade.final_scores.append(average)
                elif category == 'quizzes':
                    Grade.quizzes = average
                    Grade.quizzes_scores.append(average)
                elif category == 'midterm':
                    Grade.midterm = average
                    Grade.midterm_scores.append(average)
                elif category == 'attendance':
                    Grade.attendance = average
                    Grade.attendance_scores.append(average)

def get_grade(score):
    """
    Converts a numeric score into a letter grade based on thresholds.
    """
    if score >= Grade.a:
        return "A"
    elif score >= Grade.b:
        return "B"
    elif score >= Grade.c:
        return "C"
    elif score >= Grade.d:
        return "D"
    else:
        return "F"

def improve_lowest_category():
    """
    Identifies the category with the lowest score.
    """
    categories = {
        'test': Grade.test,
        'homework': Grade.homework,
        'project': Grade.project,
        'final': Grade.final,
        'quizzes': Grade.quizzes,
        'midterm': Grade.midterm,
        'attendance': Grade.attendance
    }
    lowest_category = min(categories, key=categories.get)
    return lowest_category

if __name__ == "__main__":
    # ---- RUN ----
    scanning()

    weighted_average = (
        Grade.test * Grade.test_weight / 100 +
        Grade.homework * Grade.homework_weight / 100 +
        Grade.project * Grade.project_weight / 100 +
        Grade.final * Grade.final_weight / 100 +
        Grade.quizzes * Grade.quizzes_weight / 100 +
        Grade.midterm * Grade.midterm_weight / 100 +
        Grade.attendance * Grade.attendance_weight / 100
    )

    letter_grade = get_grade(weighted_average)

    print("Weighted average is:", f"{weighted_average:.2f}")
    print("Letter grade is:", letter_grade)
    print("Lowest scoring category is:", improve_lowest_category())
