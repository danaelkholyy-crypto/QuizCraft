from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class Question(models.Model):
    

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('pending', 'Pending Review'),
        ('published', 'Published'),
        ('rejected', 'Rejected'),
    ]

    ANSWER_CHOICES = [
        ('A', 'Option A'),
        ('B', 'Option B'),
        ('C', 'Option C'),
        ('D', 'Option D'),
    ]

    text = models.TextField()

    created_by = models.ForeignKey(
    'accounts.User',
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name='created_questions'
)

    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    week = models.PositiveIntegerField()

    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)

    correct_answer = models.CharField(
        max_length=1,
        choices=ANSWER_CHOICES
    )

    explanation = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:50]