import os
import sys

PROJECT_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "src")
)
sys.path.insert(0, PROJECT_PATH)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django
django.setup()

from behave import given, when, then
from django.contrib.auth import get_user_model
from django.test import Client
from django.urls import reverse
from question_bank.models import Course, Question


def create_course(name):
    return Course.objects.create(
        name=name,
        course_code="AGILE" + str(Course.objects.count() + 1)
    )


def create_questions(course, count, week, status):
    for i in range(count):
        Question.objects.create(
            text=f"Question {Question.objects.count() + 1}",
            course=course,
            week=week,
            option_a="Option A",
            option_b="Option B",
            option_c="Option C",
            option_d="Option D",
            correct_answer="A",
            status=status
        )


@given('the course "{name}" has {count:d} published questions for week {week:d}')
def step_create_published(context, name, count, week):
    context.course = create_course(name)
    create_questions(context.course, count, week, "published")


@given('the same course and week also has {draft:d} draft questions and {rejected:d} rejected questions')
def step_create_unpublished(context, draft, rejected):
    create_questions(context.course, draft, 6, "draft")
    create_questions(context.course, rejected, 6, "rejected")


@given('the course also has {count:d} published questions for week {week:d}')
def step_create_other_week(context, count, week):
    create_questions(context.course, count, week, "published")


@given("a teaching assistant account exists")
def step_create_ta(context):
    User = get_user_model()
    context.ta = User.objects.create_user(
        username="behave_ta",
        password="test123",
        role="ta"
    )
    context.course = create_course("Agile Software Engineering")


@when('the student starts a quiz for "{name}" week {week:d}')
def step_student_starts_quiz(context, name, week):
    User = get_user_model()

    student = User.objects.create_user(
        username="behave_student",
        password="test123",
        role="student"
    )

    context.client = Client()
    context.client.force_login(student)

    url = reverse("quiz", args=[context.course.id])
    context.response = context.client.get(url, {"week": week})


@when('the teaching assistant starts a quiz for "{name}" week {week:d}')
def step_ta_starts_quiz(context, name, week):
    context.client = Client()
    context.client.force_login(context.ta)

    url = reverse("quiz", args=[context.course.id])
    context.response = context.client.get(url, {"week": week})


@then("the quiz contains exactly {count:d} questions")
def step_check_question_count(context, count):
    question_ids = context.client.session.get("quiz_questions", [])
    assert len(question_ids) == count, (
        f"Expected {count} questions, got {len(question_ids)}"
    )


@then("every question in the quiz is published")
def step_check_published(context):
    question_ids = context.client.session.get("quiz_questions", [])
    questions = Question.objects.filter(id__in=question_ids)

    assert questions.count() == len(question_ids)
    assert all(q.status == "published" for q in questions)


@then("none of the questions is a draft or rejected")
def step_check_no_unpublished(context):
    step_check_published(context)


@then("every question belongs to week 6")
def step_check_week(context):
    question_ids = context.client.session.get("quiz_questions", [])
    questions = Question.objects.filter(id__in=question_ids)

    assert all(q.week == 6 for q in questions)


@then("the quiz is not started")
def step_quiz_not_started(context):
    assert "quiz_questions" not in context.client.session


@then("the student sees a message that there are not enough questions")
def step_not_enough_questions(context):
    content = context.response.content.decode().lower()
    assert "not enough" in content


@then("the student sees a message that only students can take quizzes")
def step_only_students(context):
    content = context.response.content.decode().lower()
    assert "only students" in content