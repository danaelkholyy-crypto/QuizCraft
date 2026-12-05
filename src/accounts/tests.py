from django.test import TestCase
from django.contrib.auth import get_user_model

User = get_user_model()


class UserModelTests(TestCase):

    def test_user_default_role_is_student(self):
        user = User.objects.create_user(
            username='student1',
            password='test123'
        )
        self.assertEqual(user.role, 'student')

    def test_user_can_have_ta_role(self):
        user = User.objects.create_user(
            username='ta1',
            password='test123',
            role='ta'
        )
        self.assertEqual(user.role, 'ta')

    def test_user_can_have_instructor_role(self):
        user = User.objects.create_user(
            username='instructor1',
            password='test123',
            role='instructor'
        )
        self.assertEqual(user.role, 'instructor')