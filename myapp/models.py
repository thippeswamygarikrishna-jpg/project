from django.db import models

class Task(models.Model):
    task_name = models.CharField(max_length=100)
    description = models.TextField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.task_name