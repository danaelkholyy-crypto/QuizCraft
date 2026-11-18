

MIN_SCORE = 0
MAX_SCORE = 100

A_MIN = 90
B_MIN = 80
C_MIN = 70
D_MIN = 60

GRADE_A = "A"
GRADE_B = "B"
GRADE_C = "C"
GRADE_D = "D"
GRADE_F = "F"


def validate_score(score):
    if score < MIN_SCORE or score > MAX_SCORE:
        raise ValueError("Score must be between 0 and 100")


def letter_grade(score):
    validate_score(score)

    if score >= A_MIN:
        return GRADE_A
    elif score >= B_MIN:
        return GRADE_B
    elif score >= C_MIN:
        return GRADE_C
    elif score >= D_MIN:
        return GRADE_D
    return GRADE_F
