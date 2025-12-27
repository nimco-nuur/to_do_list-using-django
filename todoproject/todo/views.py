from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def todo_list(request):
    if request.method == "POST":
        title = request.POST.get("title")
        Task.objects.create(title=title)
        return redirect("/")

    tasks = Task.objects.all()
    return render(request, "todo.html", {"tasks": tasks})


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("/")


def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect("/")
