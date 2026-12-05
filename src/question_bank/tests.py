from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Course, Question

User = get_user_model()


class CourseTests(TestCase):

    def test_course_creation(self):
        course = Course.objects.create(
            name='Computer Networks',
            course_code='CN101'
        )

        self.assertEqual(course.name, 'Computer Networks')
        self.assertEqual(course.course_code, 'CN101')


class QuestionTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='ta1',
            password='test123',
            role='ta'
        )

        self.course = Course.objects.create(
            name='Computer Networks',
            course_code='CN101'
        )

    def test_question_creation(self):
        question = Question.objects.create(
            text='What is a computer network?',
            created_by=self.user,
            course=self.course,
            week=1,
            option_a='A',
            option_b='B',
            option_c='C',
            option_d='D',
            correct_answer='A',
            status='draft'
        )

        self.assertEqual(question.status, 'draft')
        self.assertEqual(question.created_by, self.user)

    def test_question_default_status(self):
        question = Question.objects.create(
            text='What is an IP address?',
            course=self.course,
            week=2,
            option_a='A',
            option_b='B',
            option_c='C',
            option_d='D',
            correct_answer='B'
        )

        self.assertEqual(question.status, 'draft')