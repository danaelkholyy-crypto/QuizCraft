import random

from django.contrib.auth.decorators import login_required
from django.db import models
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from question_bank.models import Course, Question

from .models import QuizAnswer, QuizAttempt


@login_required
def quiz_view(request, course_id):

    if request.user.role != 'student':
        return HttpResponse("Only students can take quizzes.")

    course = get_object_or_404(Course, id=course_id)

    if request.method == 'GET':

        selected_week = request.GET.get('week')

        questions_query = Question.objects.filter(
            course_id=course_id,
            status='published'
        )

        if selected_week and selected_week.isdigit():
            questions_query = questions_query.filter(
                week=int(selected_week)
            )

        questions = list(questions_query)

        if len(questions) < 10:
            return render(request, 'quizzes/no_questions.html', {
                'course': course,
                'message': (
                    'There are not enough published questions '
                    'to start a quiz. You need at least 10 questions.'
                )
            })

        random.shuffle(questions)
        questions = questions[:10]

        request.session['quiz_questions'] = [
            question.id for question in questions
        ]

        return render(request, 'quizzes/quiz.html', {
            'course': course,
            'questions': questions
        })

    elif request.method == 'POST':

        question_ids = request.session.get('quiz_questions', [])

        questions = Question.objects.filter(
            id__in=question_ids,
            course_id=course_id,
            status='published'
        )

        if not question_ids or questions.count() != len(question_ids):
            return HttpResponse(
                "Quiz session expired. Please start again."
            )

        attempt = QuizAttempt.objects.create(
            student=request.user,
            course=course,
            total_questions=len(question_ids)
        )

        correct_count = 0

        for question in questions:
            selected = request.POST.get(
                f'question_{question.id}', ''
            )

            is_correct = selected == question.correct_answer

            if is_correct:
                correct_count += 1

            QuizAnswer.objects.create(
                attempt=attempt,
                question=question,
                selected_answer=selected,
                is_correct=is_correct
            )

        attempt.score = int(
            (correct_count / len(question_ids)) * 100 + 0.5
        )
        attempt.save()

        del request.session['quiz_questions']

        return redirect('quiz_result', attempt_id=attempt.id)


@login_required
def quiz_result(request, attempt_id):

    attempt = get_object_or_404(
        QuizAttempt,
        id=attempt_id,
        student=request.user
    )

    answers = attempt.answers.select_related('question')

    return render(request, 'quizzes/result.html', {
        'attempt': attempt,
        'answers': answers
    })

@login_required
def student_dashboard(request):
    if request.user.role != 'student':
        return HttpResponse("Only students can access this page.")

    courses = Course.objects.all()

    attempts = QuizAttempt.objects.filter(
        student=request.user
    )

    total_attempts = attempts.count()

    average_score = attempts.aggregate(
        models.Avg('score')
    )['score__avg'] or 0

    return render(request, 'quizzes/dashboard.html', {
        'courses': courses,
        'attempts': attempts,
        'total_attempts': total_attempts,
        'average_score': round(average_score, 2),
    })

@login_required
def quiz_history(request):
    if request.user.role != 'student':
        return HttpResponse("Only students can access this page.")

    attempts = QuizAttempt.objects.filter(
        student=request.user
    ).select_related('course').order_by('-date_taken')

    return render(request, 'quizzes/quiz_history.html', {
        'attempts': attempts
    })

@login_required
def student_profile(request):
    if request.user.role != 'student':
        return HttpResponse("Only students can access this page.")

    attempts = QuizAttempt.objects.filter(student=request.user)

    total_attempts = attempts.count()

    average_score = 0
    if total_attempts > 0:
        average_score = round(
            sum(attempt.score for attempt in attempts) / total_attempts
        )

    return render(request, 'quizzes/profile.html', {
        'user': request.user,
        'total_attempts': total_attempts,
        'average_score': average_score,
    })

@login_required
def edit_profile(request):
    if request.user.role != 'student':
        return HttpResponse("Only students can edit their profile.")

    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()

        return redirect('student_profile')

    return render(request, 'quizzes/edit_profile.html', {
    'user': request.user
})

@login_required
def course_history(request, course_id):
    if request.user.role != 'student':
        return HttpResponse("Only students can access this page.")

    course = get_object_or_404(Course, id=course_id)

    attempts = QuizAttempt.objects.filter(
        student=request.user,
        course=course
    ).order_by('-date_taken')

    return render(request, 'quizzes/quiz_history.html', {
        'attempts': attempts,
        'course': course,
    })