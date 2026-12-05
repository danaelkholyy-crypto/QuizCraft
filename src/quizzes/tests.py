from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from question_bank.models import Course, Question

from .models import QuizAnswer, QuizAttempt

User = get_user_model()


class QuizViewTests(TestCase):

    def setUp(self):
        self.student = User.objects.create_user(
            username='student1',
            password='test123',
            role='student'
        )

        self.ta = User.objects.create_user(
            username='ta1',
            password='test123',
            role='ta'
        )

        self.course = Course.objects.create(
            name='Computer Networks',
            course_code='CN101'
        )

        self.question = Question.objects.create(
            text='What is an IP address?',
            created_by=self.ta,
            course=self.course,
            week=1,
            option_a='Address',
            option_b='Protocol',
            option_c='Network',
            option_d='Computer',
            correct_answer='A',
            status='published'
        )

        self.client.login(
            username='student1',
            password='test123'
        )

    def test_quiz_view_get(self):
        for i in range(9):
            Question.objects.create(
                text=f'Test question {i}',
                created_by=self.ta,
                course=self.course,
                week=1,
                option_a='A',
                option_b='B',
                option_c='C',
                option_d='D',
                correct_answer='A',
                status='published'
            )

        response = self.client.get(
            reverse('quiz', args=[self.course.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.question.text)

    def test_quiz_with_fewer_than_10_questions(self):
        response = self.client.get(
            reverse('quiz', args=[self.course.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'not enough published questions'
        )

    def test_quiz_without_questions(self):
        empty_course = Course.objects.create(
            name='Agile',
            course_code='AG101'
        )

        response = self.client.get(
            reverse('quiz', args=[empty_course.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_quiz_post_and_calculate_score(self):
        session = self.client.session
        session['quiz_questions'] = [self.question.id]
        session.save()

        response = self.client.post(
            reverse('quiz', args=[self.course.id]),
            {
                f'question_{self.question.id}': 'A'
            }
        )

        attempt = QuizAttempt.objects.get(student=self.student)

        self.assertEqual(attempt.score, 100)
        self.assertEqual(attempt.total_questions, 1)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(QuizAnswer.objects.count(), 1)

    def test_quiz_post_wrong_answer(self):
        session = self.client.session
        session['quiz_questions'] = [self.question.id]
        session.save()

        self.client.post(
            reverse('quiz', args=[self.course.id]),
            {
                f'question_{self.question.id}': 'B'
            }
        )

        attempt = QuizAttempt.objects.get(student=self.student)

        self.assertEqual(attempt.score, 0)

    def test_expired_quiz_session(self):
        response = self.client.post(
            reverse('quiz', args=[self.course.id]),
            {}
        )

        self.assertContains(
            response,
            'Quiz session expired',
            status_code=200
        )

    def test_quiz_result(self):
        attempt = QuizAttempt.objects.create(
            student=self.student,
            course=self.course,
            score=100,
            total_questions=1
        )

        response = self.client.get(
            reverse('quiz_result', args=[attempt.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_student_dashboard(self):
        response = self.client.get(
            reverse('dashboard')
        )

        self.assertEqual(response.status_code, 200)

    def test_quiz_history(self):
        response = self.client.get(
            reverse('quiz_history')
        )

        self.assertEqual(response.status_code, 200)

    def test_student_profile(self):
        response = self.client.get(
            reverse('student_profile')
        )

        self.assertEqual(response.status_code, 200)

    def test_edit_profile_get(self):
        response = self.client.get(
            reverse('edit_profile')
        )

        self.assertEqual(response.status_code, 200)

    def test_edit_profile_post(self):
        response = self.client.post(
            reverse('edit_profile'),
            {
                'first_name': 'Dana',
                'last_name': 'Test',
                'email': 'dana@example.com'
            }
        )

        self.student.refresh_from_db()

        self.assertEqual(self.student.first_name, 'Dana')
        self.assertEqual(self.student.last_name, 'Test')
        self.assertEqual(self.student.email, 'dana@example.com')
        self.assertEqual(response.status_code, 302)

    def test_course_history(self):
        response = self.client.get(
            reverse('course_history', args=[self.course.id])
        )

        self.assertEqual(response.status_code, 200)

    def test_ta_cannot_access_student_dashboard(self):
        self.client.logout()
        self.client.login(username='ta1', password='test123')

        response = self.client.get(
            reverse('dashboard')
        )

        self.assertContains(
            response,
            'Only students',
            status_code=200
        )