from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from allauth.socialaccount.models import SocialAccount
from todosapp.models import Task

# Create your views here.
def custom_login(request):
    return redirect('/accounts/google/login/')

def custom_logout(request):
    logout(request)
    return redirect('/')

@login_required
def profile(request):
    todos = Task.objects.filter(user=request.user)
    count_todos = todos.count()

    completed_todo = todos.filter(complete=True)
    count_completed_todo = completed_todo.count()

    incompleted = count_todos - count_completed_todo

    # Get avatar if available from social account
    try:
        avatar = SocialAccount.objects.get(user=request.user).get_avatar_url()
    except SocialAccount.DoesNotExist:
        avatar = None

    return render(request, 'account/profile.html', {
        'completed': count_completed_todo,
        'remaining': incompleted,
        'avatar': avatar,
        'user': request.user
    })