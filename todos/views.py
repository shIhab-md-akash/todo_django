from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def home(request):
    if request.user.is_authenticated:
        return redirect('task-list')
    return render(request, 'todos/home.html')


@login_required
def task_list(request):
    filter_by = request.GET.get('filter', 'all')
    tasks = Task.objects.filter(user=request.user)

    if filter_by == 'active':
        tasks = tasks.filter(completed=False)
    elif filter_by == 'completed':
        tasks = tasks.filter(completed=True)

    total = Task.objects.filter(user=request.user).count()
    done = Task.objects.filter(user=request.user, completed=True).count()

    context = {
        'tasks': tasks,
        'filter_by': filter_by,
        'total': total,
        'done': done,
        'remaining': total - done,
    }
    return render(request, 'todos/task_list.html', context)


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Task added.')
            return redirect('task-list')
    else:
        form = TaskForm()
    return render(request, 'todos/task_form.html', {'form': form, 'heading': 'Add a New Task'})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated.')
            return redirect('task-list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todos/task_form.html', {'form': form, 'heading': 'Edit Task'})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted.')
        return redirect('task-list')
    return render(request, 'todos/task_confirm_delete.html', {'task': task})


@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task-list')
