from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("task_name", "completed")
    list_filter = ("completed",)
    search_fields = ("task_name", "description")
    ordering = ("completed", "-id")
    list_editable = ("completed",)
    list_per_page = 25