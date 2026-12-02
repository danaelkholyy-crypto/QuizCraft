from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.views.decorators.http import require_POST
from .models import Question
from .forms import QuestionForm
from .models import Question, Course
from quizzes.models import QuizAttempt



@login_required
def add_question(request):
    if request.user.role != 'ta':
        return HttpResponse("Only Teaching Assistants can add questions.")

    if request.method == 'POST':

        form = QuestionForm(request.POST)

        if form.is_valid():

            question = form.save(commit=False)
            question.status = 'pending'
            question.created_by = request.user
            question.save()

            selected_course = request.POST.get('course')
            selected_week = request.POST.get('week')

            form = QuestionForm(initial={
                'course': selected_course,
                'week': selected_week
            })

            return render(request, 'question_bank/add_question.html', {
                'form': form,
                'success': True
            })

    else:

        initial_data = {
            'course': request.GET.get('course'),
            'week': request.GET.get('week')
        }

        form = QuestionForm(initial=initial_data)

    return render(request, 'question_bank/add_question.html', {
        'form': form
    }) 

from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST


@login_required
def review_questions(request):
    if request.user.role != 'instructor':
        return HttpResponse("Only instructors can review questions.")

    questions = Question.objects.filter(
        status='pending'
    ).select_related('course')

    return render(request, 'question_bank/review_questions.html', {
        'questions': questions
    })


@login_required
@require_POST
def update_question_status(request, question_id):
    if request.user.role != 'instructor':
        return HttpResponse("Only instructors can review questions.")

    question = get_object_or_404(Question, id=question_id)

    action = request.POST.get('action')

    if action == 'approve':
        question.status = 'published'
    elif action == 'reject':
        question.status = 'rejected'

    question.save()

    return redirect('review_questions')

@login_required
def ta_dashboard(request):
    if request.user.role != 'ta':
        return HttpResponse("Only Teaching Assistants can access this page.")

    courses = Course.objects.all()

    selected_course = request.GET.get('course')

    questions = Question.objects.filter(
        created_by=request.user
    ).select_related('course').order_by('-created_at')

    if selected_course:
        questions = questions.filter(course_id=selected_course)

    pending_count = questions.filter(status='pending').count()
    published_count = questions.filter(status='published').count()

    # Students' grades
    student_attempts = QuizAttempt.objects.select_related(
        'student', 'course'
    ).order_by('-date_taken')

    if selected_course:
        student_attempts = student_attempts.filter(
            course_id=selected_course
        )

    return render(request, 'question_bank/ta_dashboard.html', {
        'questions': questions,
        'pending_count': pending_count,
        'published_count': published_count,
        'courses': courses,
        'selected_course': selected_course,
        'student_attempts': student_attempts,
    })

@login_required
def instructor_dashboard(request):
    if request.user.role != 'instructor':
        return HttpResponse("Only instructors can access this page.")

    # Statistics
    pending_count = Question.objects.filter(status='pending').count()
    published_count = Question.objects.filter(status='published').count()
    rejected_count = Question.objects.filter(status='rejected').count()

    # Filter options
    courses = Course.objects.all()
    questions = Question.objects.select_related(
        'course', 'created_by'
    ).order_by('-created_at')

    selected_course = request.GET.get('course', '')
    selected_week = request.GET.get('week', '')
    selected_status = request.GET.get('status', '')

    # Apply filters
    if selected_course:
        questions = questions.filter(course_id=selected_course)

    if selected_week:
        if selected_week.isdigit():
            questions = questions.filter(week=int(selected_week))

    if selected_status in ['pending', 'published', 'rejected', 'draft']:
        questions = questions.filter(status=selected_status)

    return render(request, 'question_bank/instructor_dashboard.html', {
        'pending_count': pending_count,
        'published_count': published_count,
        'rejected_count': rejected_count,
        'courses': courses,
        'questions': questions,
        'selected_course': selected_course,
        'selected_week': selected_week,
        'selected_status': selected_status,
    })