from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_task_list_renders_existing_task(self):
        Task.objects.create(task_name="Review the project", description="Check the final page")

        response = self.client.get(reverse("task_list"))

        self.assertContains(response, "Review the project")
        self.assertContains(response, "Check the final page")

    def test_create_task(self):
        response = self.client.post(
            reverse("create_task"),
            {"title": "Write documentation", "description": "Add setup steps"},
        )

        self.assertRedirects(response, reverse("task_list"))
        self.assertTrue(Task.objects.filter(task_name="Write documentation").exists())

    def test_create_task_requires_title(self):
        response = self.client.post(
            reverse("create_task"),
            {"title": "   ", "description": "Missing title"},
        )

        self.assertRedirects(response, reverse("task_list"))
        self.assertFalse(Task.objects.exists())

    def test_toggle_task(self):
        task = Task.objects.create(task_name="Complete the template")

        response = self.client.post(reverse("toggle_task", args=[task.id]))

        self.assertRedirects(response, reverse("task_list"))
        task.refresh_from_db()
        self.assertTrue(task.completed)

    def test_delete_task(self):
        task = Task.objects.create(task_name="Remove this task")

        response = self.client.post(reverse("delete_task", args=[task.id]))

        self.assertRedirects(response, reverse("task_list"))
        self.assertFalse(Task.objects.filter(id=task.id).exists())

    def test_clear_completed_tasks(self):
        completed = Task.objects.create(task_name="Completed", completed=True)
        pending = Task.objects.create(task_name="Pending")

        response = self.client.post(reverse("clear_completed"))

        self.assertRedirects(response, reverse("task_list"))
        self.assertFalse(Task.objects.filter(id=completed.id).exists())
        self.assertTrue(Task.objects.filter(id=pending.id).exists())
