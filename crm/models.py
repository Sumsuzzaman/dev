from django.db import models

# Create your models here.

class DailyNote(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Note from {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"
