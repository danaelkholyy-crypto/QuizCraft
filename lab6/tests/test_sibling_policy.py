from invoice import SiblingPolicy, make_invoice
from registration import Student


class FakeWriter:
    def write(self, student_id, text):
        self.saved = (student_id, text)


def test_sibling_policy_gives_ten_percent_off():
    assert SiblingPolicy().fee(6) == 6480


def test_make_invoice_accepts_sibling_kind():
    student = Student("2023001")
    student.register("SET312", 3)
    student.register("SET472", 3)
    assert make_invoice(student, "sibling", writer=FakeWriter()) == 6480
