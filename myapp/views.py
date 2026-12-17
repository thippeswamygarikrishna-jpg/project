from django.contrib import messages
from django.http import HttpResponseNotAllowed
from django.shortcuts import get_object_or_404, redirect, render

from .models import Task


def task_list(request):
    tasks = list(Task.objects.order_by("completed", "-id"))
    pending_count = sum(not task.completed for task in tasks)
    context = {
        "tasks": tasks,
        "pending_count": pending_count,
        "completed_count": len(tasks) - pending_count,
    }
    return render(request, "myapp/task_list.html", context)


def create_task(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    title = request.POST.get("title", "").strip()
    description = request.POST.get("description", "").strip()

    if not title:
        messages.error(request, "Please enter a task title.")
        return redirect("task_list")

    Task.objects.create(task_name=title, description=description)
    messages.success(request, "Task added successfully.")
    return redirect("task_list")


def toggle_task(request, task_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("task_list")


def delete_task(request, task_id):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    task = get_object_or_404(Task, id=task_id)
    task.delete()
    messages.success(request, "Task deleted.")
    return redirect("task_list")


def clear_completed(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])

    deleted_count, _ = Task.objects.filter(completed=True).delete()
    if deleted_count:
        messages.success(request, f"Removed {deleted_count} completed task(s).")
    return redirect("task_list")
