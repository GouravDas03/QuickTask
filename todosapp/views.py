from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm, UpdateTaskForm
import os
from django.contrib.auth.decorators import login_required

# from django.http import HttpResponse
# from django.views.decorators.csrf import csrf_exempt
# from google.oauth2 import id_token
# from google.auth.transport import requests
# Create your views here.

@login_required
def index(request):
    todos = Task.objects.filter(user=request.user)
    count_todos = todos.count()

    completed_todo = todos.filter(complete=True)
    count_completed_todo = completed_todo.count()

    incompleted = count_todos - count_completed_todo

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user=request.user
            task.save()
            return redirect('todos-index')
    else:
        form = TaskForm()

    context = {
        'todos': todos,
        'form': form,
        'count_todos': count_todos,
        'count_completed_todo': count_completed_todo,
        'incompleted': incompleted,
    }
    return render(request, 'todos/index.html', context)

@login_required
def update(request, pk):
    task = Task.objects.get(id=pk, user=request.user)
    if request.method == 'POST':
        form = UpdateTaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('todos-index')
    else:
        form = UpdateTaskForm(instance=task)
    context = {
        'form': form
    }
    return render(request, 'todos/update_task.html', context)


@login_required
def delete(request, pk):
    task = Task.objects.get(id=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('todos-index')
    return render(request, 'todos/delete_task.html')

# @csrf_exempt
# def sign_in(request):
#     return render(request, 'account/login.html')

# @csrf_exempt
# def auth_receiver(request):
#     """
#     Google calls this URL after the user has signed in with their Google account.
#     """
#     print('Inside')
#     token = request.POST['credential']

#     try:
#         user_data = id_token.verify_oauth2_token(
#             token, requests.Request(), os.environ['GOOGLE_OAUTH_CLIENT_ID']
#         )
#     except ValueError:
#         return HttpResponse(status=403)

#     # In a real app, I'd also save any new user here to the database.
#     # You could also authenticate the user here using the details from Google (https://docs.djangoproject.com/en/4.2/topics/auth/default/#how-to-log-a-user-in)
#     request.session['user_data'] = user_data

#     return redirect(sign_in)

# def sign_out(request):
#     del request.session['user_data']
#     return redirect(sign_in)