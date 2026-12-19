# ---- Scores ----
MIN_SCORE = 0
MAX_SCORE = 100
SCORE_WEIGHTS = {"assignment": 0.20, "midterm": 0.30, "final": 0.50}  # must add to 1.0
PASS_SCORE = 50     # total score below this is a fail

# attendance
ATTENDANCE_MIN_PERCENT = 80  # if it is below this the student will make at a risk
VALID_ATTENDANCE_STATUS = ("Present", "Late", "Absent", "Excused")

# Limit
MIN_CREDITS = 1
MAX_CREDITS = 6
MIN_CAPACITY = 1
MAX_CAPACITY = 200
NAME_MIN_LEN = 2
NAME_MAX_LEN = 50
COURSE_NAME_MAX_LEN = 80
MIN_AGE = 15
MAX_AGE = 70
MIN_TEACHER_AGE = 21
MAX_TEACHER_AGE = 80

# Allow value
VALID_GENDERS = ("Male", "Female", "Other")
VALID_STUDENT_STATUS = ("Active", "Suspended", "Graduated")
GRADE_SCALE = [     # Grade scale: (minimum total score, letter, grade point), high to low 
    (85, "A", 4.0),
    (80, "B+", 3.5),
    (75, "B", 3.0),
    (70, "C+", 2.5),
    (65, "C", 2.0),
    (60, "D+", 1.5),
    (50, "D", 1.0),
    (0, "F", 0.0)
]

# Academic result: (minimum GPA, label), high to low
RESULT_SCALE = [
    (3.5, "Excllent"),
    (3.0,"Very Good"),
    (2.5, "Good"),
    (2.0, "Satifactory"),
    (1.0, "Probation"),
    (0.0, "Critical"),
]