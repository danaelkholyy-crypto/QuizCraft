
import pytest

from fees import calculate_fee, process_all


def test_student_fee():
    assert calculate_fee([{"h": 3}], 1) == 1050


def test_staff_child_fee():
    assert calculate_fee([{"h": 3}], 2) == 525


def test_scholarship_fee():
    assert calculate_fee([{"h": 3}], 3) == 0


def test_summer_fee():
    assert calculate_fee([{"h": 3}], 1, summer=True) == 1200


def test_discount():
    assert calculate_fee([{"h": 3}], 1, discount=100) == 950


def test_extra_fees():
    assert calculate_fee([{"h": 3}], 1, extra_fees=[50, 100]) == 1200


def test_high_fee_discount():
    assert calculate_fee([{"h": 20}], 1) == 6800


def test_invalid_student_type():
    with pytest.raises(ValueError):
        calculate_fee([{"h": 3}], 4)


def test_multiple_students():
    students = [
        {"name": "Sara", "type": 1, "courses": [{"h": 3}], "summer": False},
        {"name": "Omar", "type": 3, "courses": [{"h": 3}], "summer": False},
    ]

    assert process_all(students) == [("Sara", 1050), ("Omar", 0)]
