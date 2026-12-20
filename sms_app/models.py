from django.db import models


class SMSHistory(models.Model):
    recipient = models.CharField(max_length=20)
    message = models.TextField()
    status = models.CharField(max_length=30, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.recipient} - {self.status}"