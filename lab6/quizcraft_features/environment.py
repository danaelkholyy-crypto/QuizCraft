import os
import sys

PROJECT_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "src")
)
sys.path.insert(0, PROJECT_PATH)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")


def before_all(context):
    import django
    django.setup()

    from django.test.utils import setup_databases, setup_test_environment

    setup_test_environment()
    context.db_config = setup_databases(
        verbosity=0,
        interactive=False
    )


def before_scenario(context, scenario):
    from django.contrib.auth import get_user_model
    from question_bank.models import Course, Question
    from quizzes.models import QuizAttempt, QuizAnswer

    QuizAnswer.objects.all().delete()
    QuizAttempt.objects.all().delete()
    Question.objects.all().delete()
    Course.objects.all().delete()
    get_user_model().objects.filter(
        username__startswith="behave_"
    ).delete()


def after_all(context):
    from django.test.utils import teardown_databases, teardown_test_environment

    teardown_databases(context.db_config, verbosity=0)
    teardown_test_environment()
