
STUDENT = 1
STAFF_CHILD = 2
SCHOLARSHIP = 3

CREDIT_HOUR_FEE = 350
STAFF_DISCOUNT_RATE = 0.5
HIGH_FEE_LIMIT = 6000
HIGH_FEE_DISCOUNT = 200
SUMMER_FEE = 150


def calculate_course_fee(courses, student_type):
    """Calculate fees based on student type."""
    rates = {
        STUDENT: 1,
        STAFF_CHILD: STAFF_DISCOUNT_RATE,
        SCHOLARSHIP: 0,
    }

    if student_type not in rates:
        raise ValueError("Invalid student type")

    return sum(
        course["h"] * CREDIT_HOUR_FEE * rates[student_type]
        for course in courses
    )


def apply_adjustments(total, summer, discount, extra_fees):
    """Apply discounts and additional fees."""
    if total > HIGH_FEE_LIMIT:
        total -= HIGH_FEE_DISCOUNT

    if summer:
        total += SUMMER_FEE

    if discount is not None:
        total -= discount

    return total + sum(extra_fees)


def calculate_fee(
    courses,
    student_type,
    summer=False,
    discount=None,
    extra_fees=None,
):
    """Calculate a student's total tuition fee."""
    if extra_fees is None:
        extra_fees = []

    total = calculate_course_fee(courses, student_type)

    return apply_adjustments(total, summer, discount, extra_fees)


def report_fee(courses, student_type, summer=False, discount=None):
    """Calculate and return a student's fee."""
    return calculate_fee(courses, student_type, summer, discount)


def process_all(students):
    """Calculate fees for all students."""
    results = []

    for student in students:
        fee = calculate_fee(
            student["courses"],
            student["type"],
            student["summer"],
        )
        results.append((student["name"], fee))

    return results
