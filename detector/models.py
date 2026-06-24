from django.db import models

class MessageHistory(models.Model):
    message = models.TextField()
    result = models.CharField(max_length=50)

    def __str__(self):
        return self.message