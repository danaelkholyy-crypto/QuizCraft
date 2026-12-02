from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_redirect(request):
    role = request.user.role

    if role == 'student':
        return redirect('dashboard')

    elif role == 'ta':
        return redirect('ta_dashboard')

    elif role == 'instructor':
        return redirect('instructor_dashboard')

    return redirect('login')